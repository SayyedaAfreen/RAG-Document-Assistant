#!/usr/bin/env python
"""
Test script to verify RAG functionality
"""

import os
import sys
import django
from django.conf import settings

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rag_backend.settings')
django.setup()

from documents.utils import extract_text_from_pdf, chunk_text, generate_embeddings
from documents.models import Document
import chromadb

def test_text_extraction():
    """Test PDF text extraction"""
    print("Testing text extraction...")
    # This would normally test with an actual PDF file
    # For now, we'll just test the chunking function
    sample_text = "This is a sample document for testing the RAG system. " * 20
    chunks = chunk_text(sample_text, chunk_size=100, overlap=20)
    print(f"Created {len(chunks)} chunks")
    print(f"First chunk: {chunks[0][:50]}...")
    return True

def test_embedding_generation():
    """Test embedding generation"""
    print("\nTesting embedding generation...")
    sample_text = "This is a sample sentence for testing embeddings."
    embedding = generate_embeddings(sample_text)
    print(f"Generated embedding with shape: {embedding.shape}")
    return True

def test_chromadb():
    """Test ChromaDB integration"""
    print("\nTesting ChromaDB integration...")
    try:
        client = chromadb.PersistentClient(path="./backend/chroma_db")
        collection = client.get_or_create_collection(name="test_collection")
        print("ChromaDB connection successful")
        return True
    except Exception as e:
        print(f"ChromaDB test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("Running RAG System Tests...\n")
    
    tests = [
        test_text_extraction,
        test_embedding_generation,
        test_chromadb
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"Test {test.__name__} failed with error: {e}")
            results.append(False)
    
    print("\n" + "="*50)
    print("Test Results:")
    for i, (test, result) in enumerate(zip(tests, results)):
        status = "PASS" if result else "FAIL"
        print(f"{i+1}. {test.__name__}: {status}")
    
    all_passed = all(results)
    print(f"\nOverall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    return all_passed

if __name__ == "__main__":
    main()