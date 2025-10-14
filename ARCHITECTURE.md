# RAG Document Assistant - Architecture

## Overview

The RAG (Retrieval-Augmented Generation) Document Assistant is a web application that allows users to upload PDF documents, ask questions about their content, and receive AI-generated answers with source references.

## System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│   React Frontend│    │  Django Backend  │    │   Ollama (LLM)   │
│                 │    │                  │    │                  │
│ ┌─────────────┐ │    │ ┌──────────────┐ │    │ ┌──────────────┐ │
│ │File Upload  │ │    │ │PDF Processing│ │    │ │DeepSeek R1   │ │
│ ├─────────────┤ │    │ ├──────────────┤ │    │ │1.5B Model    │ │
│ │Chat Interface│ │    │ │Text Chunking │ │    │ └──────────────┘ │
│ └─────────────┘ │    │ ├──────────────┤ │    │                  │
│                 │    │ │Embedding     │ │    │                  │
│                 │    │ │Generation    │ │    │                  │
└─────────┬───────┘    │ └──────────────┘ │    └─────────▲────────┘
          │            │                  │              │
          │ API Calls  │ ┌──────────────┐ │              │
          └──────────────► ChromaDB     ├─┼──────────────┘
                       │ │(Vector Store)│ │
                       │ └──────────────┘ │
                       └─────────▲────────┘
                                 │
                       ┌─────────▼────────┐
                       │   SQLite DB      │
                       │(Document Metadata)│
                       └──────────────────┘
```

## Components

### 1. Frontend (React)

- **File Upload Component**: Handles PDF file uploads
- **Chat Interface**: Allows users to ask questions and view responses
- **State Management**: Uses React's built-in state management

### 2. Backend (Django)

- **Document Processing**: 
  - PDF text extraction using PyPDF2
  - Text chunking for optimal retrieval
  - Embedding generation using Sentence Transformers

- **Storage**:
  - SQLite for document metadata
  - ChromaDB for vector embeddings
  - File system for original PDF storage

- **API Endpoints**:
  - `/api/documents/upload` - Handle PDF uploads
  - `/api/query` - Process user queries
  - `/api/health` - Health check

### 3. Retrieval System (ChromaDB)

- Stores document chunks with their embeddings
- Performs similarity search for query embeddings
- Returns relevant document chunks for context

### 4. Generation System (Ollama + DeepSeek)

- Uses Ollama to run the DeepSeek R1 1.5B model locally
- Generates natural language responses based on retrieved context
- Provides source references for each answer

## Data Flow

1. **Document Ingestion**:
   - User uploads PDF files through the frontend
   - Backend extracts text from PDFs using PyPDF2
   - Text is chunked into manageable pieces
   - Embeddings are generated for each chunk using Sentence Transformers
   - Chunks and embeddings are stored in ChromaDB
   - Metadata is stored in SQLite

2. **Query Processing**:
   - User submits a question through the chat interface
   - Question is sent to the backend
   - Backend generates embedding for the query
   - ChromaDB performs similarity search to find relevant chunks
   - Relevant chunks are combined with the query for context
   - Context is sent to Ollama with the DeepSeek model
   - Model generates a response based on the context
   - Response and sources are returned to the frontend

3. **Response Display**:
   - AI-generated answer is displayed in the chat interface
   - Source documents and page numbers are shown
   - Users can view excerpts from the source documents

## Technologies Used

### Frontend
- React 18+
- Tailwind CSS for styling
- Axios for HTTP requests

### Backend
- Django 4.2+
- Django REST Framework
- ChromaDB for vector storage
- PyPDF2 for PDF processing
- Sentence Transformers for embeddings
- Ollama Python client

### External Services
- Ollama with DeepSeek R1 1.5B model
- ChromaDB vector database

## Security Considerations

- CSRF protection for Django views
- CORS configuration for frontend-backend communication
- File type validation for uploads
- Input sanitization for user queries

## Scalability Considerations

- ChromaDB can handle large numbers of documents
- Sentence Transformers can be optimized with GPU support
- Ollama can be scaled with model parallelization
- Django can be deployed with multiple workers