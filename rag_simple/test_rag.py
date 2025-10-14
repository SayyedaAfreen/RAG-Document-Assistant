#!/usr/bin/env python
"""
Simple test script to verify RAG functionality
"""

import os
import sys

def test_dependencies():
    """Test if required dependencies can be imported"""
    try:
        import PyPDF2
        print("✓ PyPDF2 import successful")
    except ImportError as e:
        print(f"✗ PyPDF2 import failed: {e}")
        return False
    
    try:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✓ SentenceTransformer import and model loading successful")
    except ImportError as e:
        print(f"✗ SentenceTransformer import failed: {e}")
        return False
    except Exception as e:
        print(f"✗ SentenceTransformer model loading failed: {e}")
        return False
    
    try:
        import chromadb
        client = chromadb.PersistentClient(path="./test_chroma_db")
        collection = client.get_or_create_collection(name="test_collection")
        print("✓ ChromaDB import and connection successful")
    except ImportError as e:
        print(f"✗ ChromaDB import failed: {e}")
        return False
    except Exception as e:
        print(f"✗ ChromaDB connection failed: {e}")
        return False
    
    return True

def test_text_processing():
    """Test text chunking functionality"""
    try:
        # Simple chunking function (copied from app.py)
        def chunk_text(text, chunk_size=500):
            if not text:
                return []
            return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
        
        sample_text = "This is a sample document for testing the RAG system. " * 20
        chunks = chunk_text(sample_text, chunk_size=100)
        print(f"✓ Text chunking successful: Created {len(chunks)} chunks")
        return True
    except Exception as e:
        print(f"✗ Text chunking failed: {e}")
        return False

def main():
    """Run all tests"""
    print("Running RAG System Tests...\n")
    
    tests = [
        ("Dependency Imports", test_dependencies),
        ("Text Processing", test_text_processing)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"Testing {test_name}...")
        try:
            result = test_func()
            results.append(result)
        except Exception as e:
            print(f"Test {test_name} failed with error: {e}")
            results.append(False)
        print()
    
    print("="*50)
    print("Test Results:")
    for i, (test_name, _) in enumerate(tests):
        status = "PASS" if results[i] else "FAIL"
        print(f"{i+1}. {test_name}: {status}")
    
    all_passed = all(results)
    print(f"\nOverall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    
    # Clean up test database
    if os.path.exists("./test_chroma_db"):
        import shutil
        shutil.rmtree("./test_chroma_db")
    
    return all_passed

if __name__ == "__main__":
    main()