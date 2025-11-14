# RAG Document Assistant - Application Status

## Current Status

✅ **Backend Server Running** at http://127.0.0.1:8000
- Django application with REST API endpoints
- Document upload and query processing
- PDF processing with background tasks
- Vector database (ChromaDB) for document storage
- Integration with Gemini and Ollama for answer generation

✅ **Simple RAG Implementation Working**
- Standalone Python script for basic RAG functionality
- No external dependencies except for local processing
- Demonstrates core RAG concepts

## How to Use the Application

### Option 1: Full Web Application (Recommended)
1. The backend server is already running at http://127.0.0.1:8000
2. To interact with it, open `test_api.html` in your browser
3. Use the interface to:
   - Check server health
   - Upload PDF documents
   - Query the documents with natural language questions

### Option 2: Simple Command-Line Version
Run the simple RAG implementation directly from the command line:

```bash
# Process a PDF and ask a question
python simple_rag.py --pdf test_document.pdf --query "How does the RAG system work?"

# Just ask a question (if documents were already processed)
python simple_rag.py --query "What are the key features?"
```

## API Endpoints

### Health Check
- **URL**: `http://127.0.0.1:8000/api/documents/health`
- **Method**: GET
- **Purpose**: Verify the server is running

### Upload Documents
- **URL**: `http://127.0.0.1:8000/api/documents/upload`
- **Method**: POST
- **Data**: Multipart form data with PDF files
- **Purpose**: Upload documents for processing

### Query Documents
- **URL**: `http://127.0.0.1:8000/api/query`
- **Method**: POST
- **Data**: JSON with `{"query": "your question here"}`
- **Purpose**: Ask questions about uploaded documents

## Sample Workflow

1. **Upload a document**:
   - Use the test interface or send a POST request with a PDF file to the upload endpoint

2. **Ask questions**:
   - Send queries to the query endpoint about the content of your documents

3. **View responses**:
   - Get answers with source attribution (which document and page the information came from)

## Example Queries

After uploading the sample document, try these queries:
- "How does the RAG system work?"
- "What are the key features of this implementation?"
- "What are the steps involved in the RAG process?"

## Stopping the Application

To stop the backend server:
1. Go to the terminal where it's running
2. Press `Ctrl+C` (or `Ctrl+Break` on Windows)

## Next Steps

1. Try uploading your own PDF documents
2. Experiment with different types of questions
3. Explore the code in the `backend/` directory to understand how it works
4. Check the `frontend/` directory for the React-based user interface (requires Node.js to build)

## Troubleshooting

If you encounter issues:
1. Make sure the backend server is still running
2. Check the terminal output for any error messages
3. Verify you're using the correct URLs and data formats
4. Ensure required dependencies are installed (`pip install -r backend/requirements.txt`)