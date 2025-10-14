# RAG Document Assistant - Usage Guide

## Getting Started

### Prerequisites

1. **Python 3.9+** installed on your system
2. **Node.js 16+** installed on your system
3. **Ollama** installed and running
4. **Git** (optional, for cloning the repository)

### Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Run the appropriate start script for your operating system:
   - **Windows**: `start.bat`
   - **Linux/Mac**: `./start.sh`

Alternatively, follow the manual setup in [SETUP.md](SETUP.md).

## Using the Application

### 1. Starting the Application

After running the start script:
- The backend server will start on `http://localhost:8000`
- The frontend development server will start on `http://localhost:5173`

### 2. Uploading Documents

1. Open your browser and navigate to `http://localhost:5173`
2. In the "Upload Documents" section, click the upload area or drag and drop PDF files
3. Click "Upload Documents"
4. Wait for the upload and processing to complete
5. The uploaded documents will appear in the list below the upload area

### 3. Asking Questions

1. In the "Ask Questions" section, type your question in the input field
2. Click "Ask" or press Enter
3. The system will:
   - Generate an embedding for your query
   - Search ChromaDB for relevant document chunks
   - Send the context to the DeepSeek model via Ollama
   - Display the AI-generated answer

### 4. Viewing Sources

Each answer will include a "Sources" section showing:
- The document name
- The page number
- An excerpt of the relevant text
- A "View excerpt" toggle to see more context

## Example Workflow

1. Upload a technical documentation PDF
2. Ask: "How do I install the software?"
3. The system will retrieve relevant sections and generate an answer like:
   ```
   To install the software, follow these steps:
   
   1. Download the installer from our website
   2. Run the installer executable
   3. Follow the on-screen instructions
   4. Restart your computer when prompted
   
   Sources:
   - technical_doc.pdf (Page 5)
   ```

## API Endpoints

### Upload Documents
```
POST /api/documents/upload
Content-Type: multipart/form-data

Fields:
- files: Array of PDF files
```

### Query Documents
```
POST /api/query
Content-Type: application/json

Body:
{
  "query": "Your question here"
}
```

### Health Check
```
GET /api/health
```

## Troubleshooting

### Common Issues

1. **Ollama not running**: 
   - Ensure Ollama is installed and running
   - Check that the DeepSeek model is pulled: `ollama pull deepseek-r1:1.5b`

2. **Port conflicts**:
   - The frontend uses port 5173 by default
   - The backend uses port 8000 by default
   - Modify the ports in `frontend/vite.config.js` and `backend/runserver` if needed

3. **Upload errors**:
   - Ensure files are in PDF format
   - Check file size limits
   - Verify the backend server is running

### Clearing Data

To start fresh:
1. Stop the application
2. Delete the `backend/chroma_db` directory
3. Delete the `backend/db.sqlite3` file
4. Delete the `backend/media` directory
5. Restart the application

## Customization

### Changing the LLM

To use a different model:
1. Pull the model with Ollama: `ollama pull <model-name>`
2. Update the model name in `backend/documents/views.py` in the `ollama.generate()` call

### Adjusting Chunk Size

To change how documents are chunked:
1. Modify the `chunk_size` parameter in `backend/documents/views.py` in the `chunk_text()` call
2. Consider the trade-off between granularity and context

### Modifying Embedding Model

To use a different embedding model:
1. Update the model name in `backend/documents/utils.py`
2. Install any required dependencies
3. Note that changing the model may require reprocessing existing documents