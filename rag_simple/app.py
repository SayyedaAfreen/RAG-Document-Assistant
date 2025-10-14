import os
import json
import uuid
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import PyPDF2
from sentence_transformers import SentenceTransformer
import chromadb
import ollama

app = Flask(__name__)
CORS(app)

# Initialize components
model = SentenceTransformer('all-MiniLM-L6-v2')
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="documents")

# Store for uploaded documents
uploaded_documents = {}

def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file"""
    text_pages = []
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text = page.extract_text()
            text_pages.append(text.strip())
    return text_pages

def chunk_text(text, chunk_size=500):
    """Split text into chunks"""
    if not text:
        return []
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

@app.route('/upload', methods=['POST'])
def upload_document():
    """Handle PDF upload and processing"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not file.filename.endswith('.pdf'):
        return jsonify({'error': 'Only PDF files are allowed'}), 400
    
    # Save file
    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join('uploads', filename)
    file.save(file_path)
    
    # Extract text
    text_pages = extract_text_from_pdf(file_path)
    
    # Process each page
    doc_id = str(uuid.uuid4())
    all_chunks = []
    
    for page_num, page_text in enumerate(text_pages):
        chunks = chunk_text(page_text)
        for chunk_num, chunk in enumerate(chunks):
            # Generate embedding
            embedding = model.encode(chunk).tolist()
            
            # Store in ChromaDB
            collection.add(
                documents=[chunk],
                metadatas=[{
                    "doc_id": doc_id,
                    "filename": file.filename,
                    "page": page_num + 1,
                    "chunk": chunk_num + 1
                }],
                ids=[f"{doc_id}_{page_num}_{chunk_num}"],
                embeddings=[embedding]
            )
            
            all_chunks.append({
                'text': chunk,
                'page': page_num + 1,
                'chunk': chunk_num + 1
            })
    
    # Store document info
    uploaded_documents[doc_id] = {
        'filename': file.filename,
        'chunks': all_chunks
    }
    
    return jsonify({
        'message': 'Document processed successfully',
        'doc_id': doc_id
    })

@app.route('/query', methods=['POST'])
def query_document():
    """Handle user queries"""
    data = request.json
    query = data.get('query', '')
    
    if not query:
        return jsonify({'error': 'Query is required'}), 400
    
    # Generate query embedding
    query_embedding = model.encode(query).tolist()
    
    # Search in ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )
    
    if not results['documents'][0]:
        return jsonify({
            'answer': 'No relevant information found in the documents.',
            'sources': []
        })
    
    # Prepare context
    context = "\n\n".join(results['documents'][0])
    sources = []
    
    for metadata in results['metadatas'][0]:
        sources.append({
            'filename': metadata['filename'],
            'page': metadata['page']
        })
    
    # Generate answer with Ollama
    prompt = f"""
    Context information is below.
    ---------------------
    {context}
    ---------------------
    Given the context information and not prior knowledge, answer the query.
    Query: {query}
    Answer:
    """
    
    try:
        response = ollama.generate(model='deepseek-r1:1.5b', prompt=prompt)
        answer = response['response'].strip()
    except Exception as e:
        answer = f"Error generating response: {str(e)}"
    
    return jsonify({
        'answer': answer,
        'sources': sources
    })

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok'})

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    # Create uploads directory if it doesn't exist
    if not os.path.exists('uploads'):
        os.makedirs('uploads')
    
    print("Starting RAG Document Assistant...")
    print("Make sure Ollama is running and the deepseek-r1:1.5b model is pulled")
    print("Access the API at http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)