# How to Use the RAG Document Assistant

## System Status
The backend server is currently running at: http://127.0.0.1:8000

## Testing the Application

### 1. Using the Test Interface
Open the test file in your browser:
- Double-click on `test_api.html` in the project folder
- Or open it directly in your browser

### 2. API Endpoints
You can test the following endpoints:

#### Health Check
- URL: `http://127.0.0.1:8000/api/documents/health`
- Method: GET
- Purpose: Check if the server is running

#### Upload Documents
- URL: `http://127.0.0.1:8000/api/documents/upload`
- Method: POST
- Data: Form data with PDF files
- Purpose: Upload documents for processing

#### Query Documents
- URL: `http://127.0.0.1:8000/api/query`
- Method: POST
- Data: JSON with query text
- Purpose: Ask questions about uploaded documents

### 3. Sample Workflow

1. First, test that the server is running by accessing the health endpoint
2. Upload a PDF document using the upload endpoint
3. Wait a moment for the document to be processed (happens in the background)
4. Ask questions about the document using the query endpoint

### 4. Example Queries
After uploading the sample document, try these queries:
- "How does the RAG system work?"
- "What are the key features of this implementation?"
- "What are the steps involved in the RAG process?"

## Troubleshooting

If you encounter issues:
1. Make sure the backend server is still running (check the terminal)
2. Check that you're using the correct URLs
3. Ensure you're sending the correct data format for each endpoint
4. Check the terminal output for any error messages

## Stopping the Server
To stop the server, go to the terminal where it's running and press Ctrl+C (or Ctrl+Break on Windows).