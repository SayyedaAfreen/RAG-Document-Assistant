import time
import os
import django
from django.conf import settings

# Add the project directory to the Python path
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rag_backend.settings')

# Setup Django
django.setup()

# Import the optimized functions
from documents.utils import extract_text_from_pdf, chunk_text, generate_embeddings

def test_pdf_processing(pdf_path):
    """Test PDF processing performance"""
    print(f"Testing PDF processing for: {pdf_path}")
    
    # Test text extraction
    start_time = time.time()
    text_pages = extract_text_from_pdf(pdf_path)
    extraction_time = time.time() - start_time
    print(f"Text extraction took: {extraction_time:.2f} seconds")
    
    # Test chunking
    start_time = time.time()
    all_chunks = []
    for page_num, page_text in enumerate(text_pages, 1):
        page_chunks = chunk_text(page_text, chunk_size=500)
        for chunk in page_chunks:
            all_chunks.append(chunk)
    chunking_time = time.time() - start_time
    print(f"Chunking {len(all_chunks)} chunks took: {chunking_time:.2f} seconds")
    
    # Test embedding generation
    start_time = time.time()
    embeddings = generate_embeddings(all_chunks)
    embedding_time = time.time() - start_time
    print(f"Embedding generation for {len(embeddings)} chunks took: {embedding_time:.2f} seconds")
    
    total_time = extraction_time + chunking_time + embedding_time
    print(f"Total processing time: {total_time:.2f} seconds")
    print(f"Average time per chunk: {total_time/len(all_chunks):.4f} seconds")
    
    return total_time

if __name__ == "__main__":
    # Test with a sample PDF if available
    pdf_files = []
    documents_dir = os.path.join(settings.MEDIA_ROOT, 'documents')
    
    if os.path.exists(documents_dir):
        for file in os.listdir(documents_dir):
            if file.endswith('.pdf'):
                pdf_files.append(os.path.join(documents_dir, file))
    
    if pdf_files:
        print(f"Found {len(pdf_files)} PDF files for testing")
        for pdf_file in pdf_files[:1]:  # Test with first file only
            test_pdf_processing(pdf_file)
    else:
        print("No PDF files found in documents directory for testing")
        # Create a simple test with sample text
        sample_text = "This is a sample text for testing the embedding generation performance. " * 100
        chunks = chunk_text(sample_text, chunk_size=500)
        print(f"Testing with {len(chunks)} sample chunks")
        
        start_time = time.time()
        embeddings = generate_embeddings(chunks)
        embedding_time = time.time() - start_time
        print(f"Embedding generation took: {embedding_time:.2f} seconds")