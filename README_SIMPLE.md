# Simple RAG System

A minimal implementation of a Retrieval-Augmented Generation (RAG) system that works without Ollama.

## Features

- Process PDF documents
- Ask questions about document content
- Get context-based answers with sources
- No external API dependencies

## Requirements

- Python 3.9+

## Installation

```bash
pip install -r requirements_simple.txt
```

## Usage

### 1. Process a Document

```bash
python simple_rag.py --pdf test_document.pdf
```

### 2. Ask Questions

```bash
python simple_rag.py --query "How does the RAG system work?"
```

### 3. Both Process and Query

```bash
python simple_rag.py --pdf test_document.pdf --query "What are the key features?"
```

## How It Works

1. **Document Processing**
   - Extracts text from PDF files
   - Splits text into chunks
   - Generates embeddings using Sentence Transformers
   - Stores embeddings in ChromaDB

2. **Query Processing**
   - Converts questions to embeddings
   - Searches for relevant document chunks
   - Returns context with source references

## Example Usage

```bash
# Process the test document
python simple_rag.py --pdf test_document.pdf

# Ask a question
python simple_rag.py --query "What is RAG?"

# Process and query in one command
python simple_rag.py --pdf test_document.pdf --query "How does the RAG system work?"
```

## Output Format

The system returns:
- **Answer**: Context information from relevant document chunks
- **Sources**: Document names and page numbers

## Dependencies

- PyPDF2: PDF text extraction
- Sentence Transformers: Embedding generation
- ChromaDB: Vector database
- NumPy: Numerical computations

## Limitations

This is a simplified implementation:
- No LLM-based answer generation (returns context directly)
- Single document processing
- Basic chunking strategy
- No web interface

For a full-featured version with LLM integration, install Ollama and use the full RAG application.