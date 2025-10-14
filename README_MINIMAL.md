# Minimal RAG System

A completely dependency-free implementation of a Retrieval-Augmented Generation (RAG) system.

## Features

- Process text documents
- Ask questions about document content
- Get context-based answers with sources
- No external dependencies required
- Works with Python 3.6+

## Usage

### 1. Process a Document

```bash
python minimal_rag.py --file test_document.txt
```

### 2. Ask Questions

```bash
python minimal_rag.py --query "What is RAG?"
```

### 3. Both Process and Query

```bash
python minimal_rag.py --file test_document.txt --query "What is RAG?"
```

## How It Works

1. **Document Processing**
   - Reads text files
   - Splits text into chunks
   - Stores chunks in memory

2. **Query Processing**
   - Performs keyword matching
   - Finds relevant document chunks
   - Returns context with source references

## Example Usage

```bash
# Process the test document
python minimal_rag.py --file test_document.txt

# Ask a question
python minimal_rag.py --query "What is RAG?"

# Process and query in one command
python minimal_rag.py --file test_document.txt --query "How does the RAG system work?"
```

## Output Format

The system returns:
- **Answer**: Context information from relevant document chunks
- **Sources**: Document names and page numbers

## Key Features

- **Zero Dependencies**: Only uses Python standard library
- **Simple Implementation**: Easy to understand and modify
- **Keyword Search**: Basic but effective search mechanism
- **Source Attribution**: Shows document names and page numbers
- **Cross-Platform**: Works on Windows, Mac, and Linux

## Limitations

This is a minimal implementation:
- No semantic search (only keyword matching)
- No LLM-based answer generation
- In-memory storage (no persistence)
- Basic chunking strategy
- No web interface

For a full-featured version with semantic search and LLM integration, you would need to install additional dependencies like:
- sentence-transformers for embeddings
- chromadb for vector storage
- ollama for LLM inference

## Extending the System

To add more features:
1. Replace keyword search with semantic search using sentence-transformers
2. Add ChromaDB or similar for persistent vector storage
3. Integrate Ollama or similar for LLM-based answer generation
4. Add a web interface using Flask or similar
5. Add PDF processing using PyPDF2

## Example Queries

Based on the test document content, try these queries:
- "What is RAG?"
- "RAG system"
- "document processing"
- "key features"
- "semantic search"

Note: The keyword search is case-sensitive and looks for exact word matches.