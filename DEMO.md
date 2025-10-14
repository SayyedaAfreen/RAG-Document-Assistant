# RAG Document Assistant - Demo Guide

## 🚀 Quick Start

Follow these steps to run the RAG Document Assistant:

### 1. Prerequisites Installation

Before running the application, ensure you have:

1. **Python 3.9+** installed
2. **Node.js 16+** installed
3. **Ollama** installed (https://ollama.ai)

### 2. Install the DeepSeek Model

Open a terminal and run:
```bash
ollama pull deepseek-r1:1.5b
```

### 3. Run the Application

#### Option A: Using Start Scripts (Recommended)

**Windows:**
```cmd
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

#### Option B: Manual Start

1. **Start the Backend:**
   ```bash
   # Navigate to the project directory
   cd backend
   
   # Create virtual environment (optional but recommended)
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Run migrations
   python manage.py migrate
   
   # Start the server
   python manage.py runserver
   ```

2. **Start the Frontend:**
   ```bash
   # In a new terminal, navigate to frontend directory
   cd frontend
   
   # Install dependencies
   npm install
   
   # Start the development server
   npm run dev
   ```

### 4. Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/

## 📝 Using the Application

### Step 1: Upload Documents

1. Go to http://localhost:5173
2. Click on the upload area in the "Upload Documents" section
3. Select one or more PDF files
4. Click "Upload Documents"
5. Wait for the processing to complete

### Step 2: Ask Questions

1. In the "Ask Questions" section, type a question about your documents
2. Click "Ask" or press Enter
3. View the AI-generated answer with source references

### Example Questions

- "What is the main topic of the document?"
- "How do I install the software described in the PDF?"
- "What are the key findings in the research paper?"
- "Summarize the methodology used in the study"

## 🧪 Testing the Application

To run the test script:

```bash
python test_rag.py
```

This will verify:
- Text extraction functionality
- Embedding generation
- ChromaDB integration

## 📁 Project Structure

```
rag-document-assistant/
├── frontend/          # React application
├── backend/           # Django application
│   ├── documents/     # Main app for document processing
│   ├── rag_backend/   # Django project settings
│   └── requirements.txt
├── start.bat          # Windows startup script
├── start.sh           # Linux/Mac startup script
├── README.md          # Project overview
├── SETUP.md           # Detailed setup instructions
├── USAGE.md           # User guide
└── ARCHITECTURE.md    # Technical documentation
```

## 🛠️ Troubleshooting

### Common Issues

1. **Ollama not running**: Ensure the Ollama service is running and the deepseek-r1:1.5b model is pulled

2. **Port conflicts**: 
   - Frontend default: 5173
   - Backend default: 8000
   - Change in `frontend/vite.config.js` and backend run command if needed

3. **Dependency issues**: 
   - Ensure virtual environment is activated
   - Reinstall dependencies if needed

4. **CORS errors**: Already configured in Django settings

### Resetting the Application

To start fresh:
1. Stop the application
2. Delete these directories:
   - `backend/chroma_db/`
   - `backend/media/`
   - `backend/db.sqlite3`
3. Restart the application

## 🎯 Features Demonstrated

✅ **PDF Upload and Processing**
- Upload multiple PDF files
- Automatic text extraction
- Document chunking for optimal retrieval

✅ **Semantic Search**
- Vector embeddings with Sentence Transformers
- ChromaDB for similarity search
- Context retrieval based on query relevance

✅ **AI-Powered Q&A**
- Ollama integration with DeepSeek R1 1.5B
- Context-aware answer generation
- Source attribution with page numbers

✅ **User Interface**
- Responsive React frontend
- File upload with drag-and-drop
- Real-time chat interface
- Source document references

The RAG Document Assistant provides a complete solution for extracting information from PDF documents using state-of-the-art AI technologies.