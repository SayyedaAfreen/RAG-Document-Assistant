import PyPDF2
import re
from sentence_transformers import SentenceTransformer
import numpy as np
import chromadb
import time

# Initialize the sentence transformer model once at module level for reuse
# Using a smaller model for efficiency
print("Loading sentence transformer model...")
model_load_start = time.time()
model = SentenceTransformer('all-MiniLM-L6-v2')
model_load_time = time.time() - model_load_start
print(f"Model loaded in {model_load_time:.2f} seconds")

def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file and return a list of text per page
    """
    text_pages = []
    
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text = page.extract_text()
            
            # Clean the text
            text = re.sub(r'\s+', ' ', text)  # Replace multiple whitespaces with single space
            text = text.strip()
            
            text_pages.append(text)
    
    return text_pages

def chunk_text(text, chunk_size=500, overlap=50):
    """
    Split text into chunks of specified size with overlap
    """
    if not text:
        return []
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        
        # Move start position for next chunk with overlap
        start = end - overlap
        
        # If remaining text is less than overlap, break
        if start >= len(text):
            break
    
    return chunks

def generate_embeddings(text):
    """
    Generate embeddings for the given text using SentenceTransformer
    """
    if not text:
        return np.zeros(384)  # Return zero vector for empty text
    
    # Generate embedding
    embedding = model.encode(text)
    return embedding

def query_chromadb(collection, query_embedding, n_results=3):
    """
    Query ChromaDB collection with the given embedding
    """
    try:
        results = collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=n_results
        )
        return results
    except Exception as e:
        print(f"Error querying ChromaDB: {e}")
        return None