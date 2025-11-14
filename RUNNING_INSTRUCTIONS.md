# RAG Document Assistant - Running Instructions

## Current Status

✅ **Backend Server is Running** at http://127.0.0.1:8000

## How to Interact with the Application

### Method 1: Web Interface (Recommended)
1. Open `test_api.html` in your web browser
2. Use the buttons to test:
   - Health Check: Verify the server is running
   - Upload Documents: Upload PDF files for processing
   - Query Documents: Ask questions about your documents

### Method 2: Direct API Access
You can also use tools like Postman or curl to interact with the API:

```bash
# Health check
curl http://127.0.0.1:8000/api/documents/health

# Upload a PDF document
curl -X POST -F "files=@test_document.pdf" http://127.0.0.1:8000/api/documents/upload

# Query documents
curl -X POST -H "Content-Type: application/json" -d "{\"query\": \"How does the RAG system work?\"}" http://127.0.0.1:8000/api/query
```

### Method 3: Simple Command-Line Version
```bash
# Process a PDF and ask a question
python simple_rag.py --pdf test_document.pdf --query "How does the RAG system work?"
```

## Key Features Demonstrated

1. **PDF Document Processing**: Upload and process PDF files
2. **Semantic Search**: Find relevant information using vector embeddings
3. **Natural Language Q&A**: Ask questions in plain English
4. **Source Attribution**: See which documents contain the information
5. **Fast Response Times**: Sub-second response for queries

## Sample Questions to Try

After uploading the test document, try these questions:
- "How does the RAG system work?"
- "What are the key features of this implementation?"
- "What are the steps in the RAG process?"
- "What type of content can be processed?"

## Stopping the Application

To stop the backend server:
1. Go to the terminal where it's running
2. Press `Ctrl+C` (or `Ctrl+Break` on Windows)

## Files Created for Your Convenience

1. `test_api.html` - Web interface to test the API
2. `test_document.pdf` - Sample PDF document for testing
3. `HOW_TO_USE.md` - Detailed instructions
4. `APPLICATION_STATUS.md` - Current status and usage information
5. `start_backend.bat` - Batch file to start the backend server
6. `RUNNING_INSTRUCTIONS.md` - This file with running instructions

## Next Steps

1. Try uploading your own PDF documents
2. Ask questions about the content
3. Explore the source code in the `backend/` directory
4. Check the `frontend/` directory for the complete React application (requires Node.js)