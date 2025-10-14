#!/usr/bin/env python3
"""
Minimal RAG implementation with minimal dependencies
"""

import os
import json
import uuid
import argparse
from typing import List, Dict

# Simple text processing functions (no external dependencies)
def extract_text_from_txt(file_path: str) -> List[str]:
    """Extract text from a text file (simulating PDF extraction)"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            # Split into pages (simulated)
            pages = content.split('\n\n')
            return [page.strip() for page in pages if page.strip()]
    except Exception as e:
        print(f"Error reading file: {e}")
        return []

def chunk_text(text: str, chunk_size: int = 200) -> List[str]:
    """Split text into chunks"""
    if not text:
        return []
    words = text.split()
    chunks = []
    current_chunk = []
    current_length = 0
    
    for word in words:
        if current_length + len(word) + 1 > chunk_size and current_chunk:
            chunks.append(' '.join(current_chunk))
            current_chunk = [word]
            current_length = len(word)
        else:
            current_chunk.append(word)
            current_length += len(word) + 1
    
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks

class SimpleStorage:
    """Simple in-memory storage (替代 ChromaDB)"""
    def __init__(self):
        self.documents = {}
        self.chunks = {}
    
    def add_document(self, doc_id: str, filename: str, chunks: List[Dict]):
        """Add a document to storage"""
        self.documents[doc_id] = {
            'filename': filename,
            'chunks': chunks
        }
        
        # Add chunks to searchable storage
        for i, chunk in enumerate(chunks):
            chunk_id = f"{doc_id}_{i}"
            self.chunks[chunk_id] = {
                'doc_id': doc_id,
                'text': chunk['text'],
                'page': chunk['page']
            }
    
    def search(self, query: str, n_results: int = 3) -> List[Dict]:
        """Simple keyword search"""
        query_words = set(query.lower().split())
        results = []
        
        for chunk_id, chunk_data in self.chunks.items():
            chunk_words = set(chunk_data['text'].lower().split())
            # Calculate simple overlap score
            score = len(query_words.intersection(chunk_words))
            if score > 0:
                results.append({
                    'chunk_id': chunk_id,
                    'text': chunk_data['text'],
                    'score': score,
                    'metadata': {
                        'filename': self.documents[chunk_data['doc_id']]['filename'],
                        'page': chunk_data['page']
                    }
                })
        
        # Sort by score and return top results
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:n_results]

class MinimalRAG:
    def __init__(self):
        """Initialize the minimal RAG system"""
        self.storage = SimpleStorage()
        self.documents = {}
        
    def process_document(self, file_path: str) -> str:
        """Process a text document and store its chunks"""
        # Extract text
        text_pages = extract_text_from_txt(file_path)
        if not text_pages:
            raise ValueError("Failed to extract text from file")
        
        # Process each page
        doc_id = str(uuid.uuid4())
        filename = os.path.basename(file_path)
        
        all_chunks = []
        for page_num, page_text in enumerate(text_pages):
            chunks = chunk_text(page_text)
            for chunk_num, chunk in enumerate(chunks):
                all_chunks.append({
                    'text': chunk,
                    'page': page_num + 1,
                    'chunk': chunk_num + 1
                })
        
        # Store document and chunks
        self.storage.add_document(doc_id, filename, all_chunks)
        self.documents[doc_id] = {
            'filename': filename,
            'chunks': all_chunks
        }
        
        return doc_id
    
    def query(self, query_text: str, n_results: int = 3) -> Dict:
        """Query the document collection"""
        # Search in storage
        results = self.storage.search(query_text, n_results)
        
        if not results:
            return {
                'answer': 'No relevant information found in the documents.',
                'sources': []
            }
        
        # Prepare context and sources
        context_parts = [result['text'] for result in results]
        context = "\n\n".join(context_parts)
        sources = []
        
        for result in results:
            sources.append({
                'filename': result['metadata']['filename'],
                'page': result['metadata']['page']
            })
        
        # Simple answer generation
        answer = f"Based on the documents, here is the context information:\n\n{context}"
        
        return {
            'answer': answer,
            'sources': sources
        }
    
    def list_documents(self) -> List[Dict]:
        """List all processed documents"""
        return [
            {
                'doc_id': doc_id,
                'filename': doc_info['filename']
            }
            for doc_id, doc_info in self.documents.items()
        ]

def main():
    """Main function to demonstrate the minimal RAG system"""
    parser = argparse.ArgumentParser(description='Minimal RAG System')
    parser.add_argument('--file', type=str, help='Path to text file to process')
    parser.add_argument('--query', type=str, help='Query to ask about the documents')
    args = parser.parse_args()
    
    # Initialize RAG system
    rag = MinimalRAG()
    
    if args.file:
        print(f"Processing document: {args.file}")
        try:
            doc_id = rag.process_document(args.file)
            print(f"Document processed successfully with ID: {doc_id}")
        except Exception as e:
            print(f"Error processing document: {e}")
            return
    
    if args.query:
        print(f"Querying: {args.query}")
        result = rag.query(args.query)
        print("\nAnswer:")
        print(result['answer'])
        print("\nSources:")
        for source in result['sources']:
            print(f"- {source['filename']} (Page {source['page']})")
    
    # Show available documents
    docs = rag.list_documents()
    if docs:
        print("\nAvailable documents:")
        for doc in docs:
            print(f"- {doc['filename']} (ID: {doc['doc_id']})")

if __name__ == "__main__":
    main()