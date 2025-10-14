# How the Simple RAG Document Assistant Works

## Overview

This is a minimal implementation of a Retrieval-Augmented Generation (RAG) system that allows users to upload PDF documents, ask questions about their content, and receive AI-generated answers with source references.

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│   Web Browser   │    │  Flask Backend   │    │   Ollama (LLM)   │
│                 │    │                  │    │                  │
│  HTML Interface │    │  PDF Processing  │    │  DeepSeek R1     │
│                 │    │  Text Chunking   │    │  1.5B Model      │
└─────────┬───────┘    │  Embedding Gen   │    └─────────▲────────┘
          │            │  ChromaDB Store  │              │
          │ HTTP       └─────────┬────────┘              │
          └──────────────────────┼───────────────────────┘
                                 │
                      ┌─────────▼────────┐
                      │   ChromaDB       │
                      │ (Vector Database)│
                      └──────────────────┘
```

## Components

### 1. Frontend (HTML + JavaScript)

A simple web interface with:
- File upload for PDF documents
- Text input for questions
- Display area for answers and sources

### 2. Backend (Flask)

Handles the core RAG functionality:

1. **Document Processing**
   - Receives PDF uploads
   - Extracts text using PyPDF2
   - Splits text into chunks

2. **Embedding Generation**
   - Uses Sentence Transformers to create vector representations
   - Stores embeddings in ChromaDB with metadata

3. **Query Processing**
   - Converts questions to embeddings
   - Searches ChromaDB for relevant chunks
   - Combines context with question for LLM

4. **Response Generation**
   - Sends context+question to Ollama/DeepSeek
   - Returns answer with source references

### 3. Data Flow

1. **Upload Phase**
   ```
   User uploads PDF → Flask extracts text → Text chunked → 
   Embeddings generated → Stored in ChromaDB
   ```

2. **Query Phase**
   ```
   User asks question → Question embedded → 
   Search ChromaDB → Retrieve context → 
   Send to LLM → Return answer + sources
   ```

## Technologies

- **Flask**: Web framework
- **PyPDF2**: PDF text extraction
- **Sentence Transformers**: Embedding generation
- **ChromaDB**: Vector database
- **Ollama**: Local LLM runtime
- **DeepSeek R1 1.5B**: Language model

## Key Features

### Simplicity
- Minimal dependencies
- Single file frontend
- Straightforward API

### Local Processing
- No external APIs required
- All data stays on your machine
- Works offline (except for initial model download)

### Source Attribution
- Answers include document names
- Page numbers for references
- Context from relevant chunks

## Limitations

This is a simplified implementation for demonstration purposes:

- No user authentication
- Single document at a time
- Basic chunking strategy
- Minimal error handling
- No persistent user sessions

For production use, you would want to add:
- User authentication
- Multi-document management
- Advanced search features
- Better error handling
- Performance optimizations