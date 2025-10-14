#!/usr/bin/env python3
"""
Simple RAG implementation without Ollama dependency
"""

import os
import json
import uuid
import argparse
from typing import List, Dict
import PyPDF2
from sentence_transformers import SentenceTransformer
import chromadb
import numpy as np

class SimpleRAG:
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        """Initialize the RAG system"""
        self.model = SentenceTransformer(model_name)
        self.chroma_client = chromadb.PersistentClient(path="./chroma_db_simple")
        self.collection = self.chroma_client.get_or_create_collection(name="documents")
        self.documents = {}
        
    def extract_text_from_pdf(self, pdf_path: str) -> List[str]:
        """Extract text from a PDF file"""
        text_pages = []
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    text_pages.append(text.strip())
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return []
        return text_pages
    
    def chunk_text(self, text: str, chunk_size: int = 500) -> List[str]:
        """Split text into chunks"""
        if not text:
            return []
        return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
    
    def process_document(self, pdf_path: str) -> str:
        """Process a PDF document and store its embeddings"""
        # Extract text
        text_pages = self.extract_text_from_pdf(pdf_path)
        if not text_pages:
            raise ValueError("Failed to extract text from PDF")
        
        # Process each page
        doc_id = str(uuid.uuid4())
        filename = os.path.basename(pdf_path)
        
        all_chunks = []
        for page_num, page_text in enumerate(text_pages):
            chunks = self.chunk_text(page_text)
            for chunk_num, chunk in enumerate(chunks):
                # Generate embedding
                embedding = self.model.encode(chunk).tolist()
                
                # Store in ChromaDB
                self.collection.add(
                    documents=[chunk],
                    metadatas=[{
                        "doc_id": doc_id,
                        "filename": filename,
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
        self.documents[doc_id] = {
            'filename': filename,
            'chunks': all_chunks
        }
        
        return doc_id
    
    def query(self, query_text: str, n_results: int = 3) -> Dict:
        """Query the document collection"""
        # Generate query embedding
        query_embedding = self.model.encode(query_text).tolist()
        
        # Search in ChromaDB
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        if not results['documents'][0]:
            return {
                'answer': 'No relevant information found in the documents.',
                'sources': []
            }
        
        # Prepare context and sources
        context = "\n\n".join(results['documents'][0])
        sources = []
        
        for metadata in results['metadatas'][0]:
            sources.append({
                'filename': metadata['filename'],
                'page': metadata['page']
            })
        
        # Simple answer generation (without LLM)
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
    """Main function to demonstrate the RAG system"""
    parser = argparse.ArgumentParser(description='Simple RAG System')
    parser.add_argument('--pdf', type=str, help='Path to PDF file to process')
    parser.add_argument('--query', type=str, help='Query to ask about the documents')
    args = parser.parse_args()
    
    # Initialize RAG system
    rag = SimpleRAG()
    
    if args.pdf:
        print(f"Processing document: {args.pdf}")
        try:
            doc_id = rag.process_document(args.pdf)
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