import os
import json
import chromadb
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from .models import Document, DocumentChunk, ChatHistory
from .utils import extract_text_from_pdf, chunk_text, generate_embeddings, query_chromadb
import ollama
import traceback
import time

# Initialize ChromaDB client
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="documents")

@csrf_exempt
@require_http_methods(["POST"])
def upload_documents(request):
    """
    Handle multiple PDF file uploads, extract text, chunk, and store embeddings
    """
    try:
        files = request.FILES.getlist('files')
        if not files:
            return JsonResponse({'error': 'No files provided'}, status=400)
        
        processed_count = 0
        
        for file in files:
            if not file.name.endswith('.pdf'):
                continue
                
            # Save file
            file_name = default_storage.save(f"documents/{file.name}", ContentFile(file.read()))
            file_path = os.path.join(settings.MEDIA_ROOT, file_name)
            
            # Create document record
            doc = Document.objects.create(
                name=file.name,
                file=file_name
            )
            
            # Extract text from PDF
            text_pages = extract_text_from_pdf(file_path)
            
            # Chunk text
            chunks = []
            for page_num, page_text in enumerate(text_pages, 1):
                page_chunks = chunk_text(page_text, chunk_size=500)
                for chunk in page_chunks:
                    chunks.append({
                        'document': doc,
                        'content': chunk,
                        'page_number': page_num
                    })
            
            # Generate embeddings and store in ChromaDB
            for i, chunk_data in enumerate(chunks):
                # Create DocumentChunk record
                doc_chunk = DocumentChunk.objects.create(
                    document=chunk_data['document'],
                    content=chunk_data['content'],
                    page_number=chunk_data['page_number']
                )
                
                # Generate embedding
                embedding = generate_embeddings(chunk_data['content'])
                
                # Store in ChromaDB
                collection.add(
                    documents=[chunk_data['content']],
                    metadatas=[{
                        "document_id": doc.id,
                        "document_name": doc.name,
                        "page_number": chunk_data['page_number'],
                        "chunk_id": doc_chunk.id
                    }],
                    ids=[f"{doc.id}_{doc_chunk.id}"],
                    embeddings=[embedding.tolist()]
                )
                
                # Update embedding in DB
                doc_chunk.embedding = json.dumps(embedding.tolist())
                doc_chunk.save()
            
            doc.processed = True
            doc.save()
            processed_count += 1
        
        return JsonResponse({
            'message': 'Documents processed successfully',
            'processed_documents': processed_count
        })
        
    except Exception as e:
        # Log the full traceback for debugging
        error_traceback = traceback.format_exc()
        print(f"Upload error: {str(e)}")
        print(f"Traceback: {error_traceback}")
        return JsonResponse({'error': str(e), 'traceback': error_traceback}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def query_documents(request):
    """
    Handle user queries using RAG approach
    """
    try:
        start_time = time.time()
        data = json.loads(request.body)
        query = data.get('query', '')
        
        if not query:
            return JsonResponse({'error': 'Query is required'}, status=400)
        
        # Log the query
        print(f"Processing query: {query}")
        
        # Generate query embedding
        embedding_start = time.time()
        query_embedding = generate_embeddings(query)
        embedding_time = time.time() - embedding_start
        print(f"Embedding generation took {embedding_time:.2f} seconds")
        
        # Query ChromaDB for relevant chunks
        chroma_start = time.time()
        results = query_chromadb(collection, query_embedding, n_results=3)
        chroma_time = time.time() - chroma_start
        print(f"ChromaDB query took {chroma_time:.2f} seconds")
        
        if not results or not results['documents']:
            return JsonResponse({
                'answer': 'No relevant documents found for your query.',
                'sources': []
            })
        
        # Prepare context for LLM
        context = "\n\n".join(results['documents'][0])
        sources = []
        
        # Keep track of unique document-page combinations to avoid duplicates
        unique_sources = set()
        
        for i, metadata in enumerate(results['metadatas'][0]):
            doc_id = metadata['document_id']
            doc_name = metadata['document_name']
            page_num = metadata['page_number']
            chunk_text = results['documents'][0][i]
            
            # Create a unique identifier for this document-page combination
            source_key = f"{doc_name}_{page_num}"
            
            # Only add if we haven't seen this document-page combination before
            if source_key not in unique_sources:
                unique_sources.add(source_key)
                sources.append({
                    'document_name': doc_name,
                    'page_number': page_num,
                    'text': chunk_text
                })
        
        # Generate response using Ollama with DeepSeek
        prompt = f"""
        Context information is below.
        ---------------------
        {context}
        ---------------------
        Given the context information and not prior knowledge, answer the query.
        Query: {query}
        Answer:
        """
        
        # Log before calling Ollama
        ollama_start = time.time()
        print("Calling Ollama API...")
        
        response = ollama.generate(
            model='deepseek-r1:1.5b', 
            prompt=prompt,
            options={
                'temperature': 0.7,
                'top_p': 0.9,
                'timeout': 120  # 2 minute timeout
            }
        )
        
        ollama_time = time.time() - ollama_start
        print(f"Ollama response took {ollama_time:.2f} seconds")
        
        answer = response['response'].strip()
        
        # Save to chat history
        ChatHistory.objects.create(
            query=query,
            response=answer,
            sources=json.dumps(sources)
        )
        
        total_time = time.time() - start_time
        print(f"Total query processing took {total_time:.2f} seconds")
        
        return JsonResponse({
            'answer': answer,
            'sources': sources
        })
        
    except Exception as e:
        error_traceback = traceback.format_exc()
        print(f"Query error: {str(e)}")
        print(f"Traceback: {error_traceback}")
        return JsonResponse({'error': str(e), 'traceback': error_traceback}, status=500)

def health_check(request):
    """
    Health check endpoint
    """
    return JsonResponse({'status': 'ok'})