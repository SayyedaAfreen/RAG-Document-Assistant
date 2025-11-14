import PyPDF2
import re
from sentence_transformers import SentenceTransformer
import numpy as np
import chromadb
import time
from concurrent.futures import ThreadPoolExecutor
import asyncio
import threading

# Initialize the sentence transformer model once at module level for reuse
# Using a smaller, faster model for efficiency
print("Loading sentence transformer model...")
model_load_start = time.time()
# Use a faster model and optimize loading
model = SentenceTransformer('all-MiniLM-L6-v2', cache_folder='./model_cache')
model_load_time = time.time() - model_load_start
print(f"Model loaded in {model_load_time:.2f} seconds")

# Thread-local storage for model to avoid conflicts in multi-threaded environments
thread_local = threading.local()

def get_model():
    """Get model instance for current thread"""
    if not hasattr(thread_local, 'model'):
        # Use cache_folder to speed up subsequent loads
        thread_local.model = SentenceTransformer('all-MiniLM-L6-v2', cache_folder='./model_cache')
    return thread_local.model

def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file and return a list of text per page
    Optimized for speed with page parallelization
    """
    try:
        text_pages = []
        
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            
            # Use ThreadPoolExecutor for parallel page processing
            # Increase workers for better parallelization
            with ThreadPoolExecutor(max_workers=min(8, len(pdf_reader.pages))) as executor:
                # Submit all pages for processing
                futures = []
                for page_num in range(len(pdf_reader.pages)):
                    futures.append(executor.submit(process_page, pdf_reader, page_num))
                
                # Collect results in order
                for future in futures:
                    try:
                        text_pages.append(future.result())
                    except Exception as e:
                        print(f"Error processing page: {e}")
                        text_pages.append("")  # Add empty string for failed pages
                        
        return text_pages
    except Exception as e:
        print(f"Error in extract_text_from_pdf: {str(e)}")
        # Try fallback method
        try:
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
        except Exception as fallback_e:
            print(f"Fallback method also failed: {str(fallback_e)}")
            raise e

def process_page(pdf_reader, page_num):
    """Process a single PDF page"""
    try:
        page = pdf_reader.pages[page_num]
        text = page.extract_text()
        
        # Clean the text
        text = re.sub(r'\s+', ' ', text)  # Replace multiple whitespaces with single space
        text = text.strip()
        
        return text
    except Exception as e:
        print(f"Error processing page {page_num}: {str(e)}")
        return ""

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
    Supports both single text (string) and batch texts (list of strings)
    Optimized with parallel processing for large batches
    """
    model = get_model()
    
    if isinstance(text, str):
        # Single text
        if not text:
            return np.zeros(384)  # Return zero vector for empty text
        
        # Generate embedding for single text
        embedding = model.encode(text, show_progress_bar=False, convert_to_numpy=True)
        return embedding
    elif isinstance(text, list):
        # Batch of texts
        if not text:
            return []
        
        # Filter out empty texts and keep track of their positions
        non_empty_texts = []
        positions = []
        embeddings = [np.zeros(384)] * len(text)  # Initialize with zero vectors
        
        for i, t in enumerate(text):
            if t and t.strip():
                non_empty_texts.append(t)
                positions.append(i)
            else:
                embeddings[i] = np.zeros(384)
        
        # Generate embeddings for non-empty texts in batch
        if non_empty_texts:
            # Use larger batch size for better performance
            batch_embeddings = model.encode(
                non_empty_texts, 
                show_progress_bar=False, 
                batch_size=64,  # Increased from 32 to 64
                convert_to_numpy=True,
                normalize_embeddings=True  # Normalize for better similarity matching
            )
            
            for pos, embedding in zip(positions, batch_embeddings):
                embeddings[pos] = embedding
        
        return embeddings
    else:
        raise ValueError("Text must be either a string or a list of strings")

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