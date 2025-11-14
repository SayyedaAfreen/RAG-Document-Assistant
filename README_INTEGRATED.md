# RAG Document Assistant - Integrated Version

A Retrieval-Augmented Generation (RAG) web application that allows users to upload PDF documents, ask questions, and receive precise, context-aware answers extracted from the uploaded documents. This version integrates the frontend and backend into a single deployable application.

## Features

- Upload PDF documents
- Ask questions about the content of uploaded documents
- Get AI-generated answers with source references
- View source PDF name, page numbers, and full text for each answer
- Single-server deployment (frontend and backend served together)

## Tech Stack

- **Frontend**: React.js with Vite
- **Backend**: Django (Python)
- **Vector Database**: ChromaDB
- **LLM**: Ollama with DeepSeek R1 1.5B
- **Embeddings**: Sentence Transformers

## Project Structure

```
rag-document-assistant/
├── frontend/              # React frontend application
├── backend/               # Django backend application
│   ├── manage.py
│   ├── rag_backend/       # Django project settings
│   ├── documents/         # Django app for document processing
│   ├── staticfiles/       # Built frontend files (generated during deployment)
│   └── requirements.txt
├── deploy_integration.py  # Deployment script
└── README_INTEGRATED.md   # This file
```

## Deployment

### Prerequisites

1. Python 3.8+
2. Node.js 16+
3. npm 8+
4. Ollama with DeepSeek R1 1.5B model

### Setup Instructions

1. **Install Python dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Install frontend dependencies:**
   ```bash
   cd frontend
   npm install
   ```

3. **Build and deploy the integrated application:**
   ```bash
   cd ..
   python deploy_integration.py
   ```

4. **Run the application:**
   ```bash
   cd backend
   python manage.py runserver
   ```

5. **Access the application:**
   Open your browser and navigate to `http://127.0.0.1:8000/`

### Development Mode

For development with hot reloading:

1. **Start the Django backend:**
   ```bash
   cd backend
   python manage.py runserver 8000
   ```

2. **Start the React frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

3. **Access the application:**
   Open your browser and navigate to `http://localhost:5173/`

## API Endpoints

- `/api/auth/signup` - User registration
- `/api/auth/login` - User login
- `/api/auth/logout` - User logout
- `/api/auth/status` - Check authentication status
- `/api/documents/upload` - Upload PDF documents
- `/api/query` - Query documents with RAG

## How It Works

1. Users upload PDF documents through the web interface
2. The backend extracts text from PDFs and splits it into chunks
3. Each chunk is converted to embeddings using Sentence Transformers
4. Embeddings are stored in ChromaDB vector database
5. When users ask questions, the system:
   - Converts the question to embeddings
   - Searches ChromaDB for relevant document chunks
   - Sends the context and question to the LLM (Ollama/DeepSeek)
   - Returns the AI-generated answer with source references

## Troubleshooting

### Common Issues

1. **Port already in use:**
   - The application uses ports 8000 (Django) and 5173 (Vite)
   - Change the ports in `backend/settings.py` and `frontend/vite.config.js` if needed

2. **Model not found:**
   - Ensure Ollama is running and the DeepSeek R1 1.5B model is downloaded
   - Run `ollama run deepseek-r1:1.5b` to download the model

3. **Frontend not building:**
   - Ensure Node.js and npm are properly installed
   - Run `npm install` in the frontend directory

### Clearing Data

To start fresh:

1. Delete the `chroma_db` directory
2. Delete the `backend/db.sqlite3` file
3. Delete the `backend/media` directory
4. Run migrations: `python manage.py migrate`

## License

This project is licensed under the MIT License.