# Running the Simple RAG Document Assistant

## Prerequisites

1. **Python 3.9 or higher**
2. **Ollama** (https://ollama.ai)
3. **Git** (optional, for cloning)

## Installation Steps

### 1. Install Ollama

Download and install Ollama from https://ollama.ai

### 2. Pull the DeepSeek Model

Open a terminal and run:
```bash
ollama pull deepseek-r1:1.5b
```

This will download the DeepSeek R1 1.5B model (approximately 1GB).

### 3. Install Python Dependencies

Navigate to the project directory and run:
```bash
pip install -r requirements.txt
```

Required packages:
- Flask (web framework)
- PyPDF2 (PDF text extraction)
- Sentence Transformers (embedding generation)
- ChromaDB (vector database)
- Ollama (Python client)

## Running the Application

### Option 1: Using Start Script

**Windows:**
```cmd
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

### Option 2: Manual Start

1. Start the Flask application:
   ```bash
   python app.py
   ```

2. The application will be available at:
   - http://localhost:5000

## Using the Application

### 1. Upload a Document

1. Click "Choose File" and select a PDF document
2. Click "Upload and Process"
3. Wait for the processing to complete (may take a few seconds)

### 2. Ask Questions

1. Type your question in the input field
2. Click "Get Answer"
3. View the AI-generated response with source references

### Example Questions

- "What is this document about?"
- "How does the RAG system work?"
- "What are the key features?"

## Directory Structure

```
rag_simple/
├── app.py              # Main Flask application
├── index.html          # Web interface
├── requirements.txt    # Python dependencies
├── start.bat           # Windows startup script
├── start.sh            # Linux/Mac startup script
├── README.md           # Project overview
├── HOW_IT_WORKS.md     # Technical documentation
├── RUNNING.md          # This file
├── uploads/            # Uploaded PDF files (created automatically)
├── chroma_db/          # Vector database (created automatically)
└── sample_document.pdf # Test document (optional)
```

## Troubleshooting

### Common Issues

1. **Ollama not running**
   - Ensure the Ollama service is running
   - Check that the deepseek-r1:1.5b model is pulled

2. **Port conflicts**
   - The application uses port 5000 by default
   - Change in app.py if needed

3. **Dependency installation errors**
   - Try upgrading pip: `pip install --upgrade pip`
   - Install packages individually if needed

4. **PDF processing errors**
   - Ensure the PDF is not password-protected
   - Check that the PDF is not corrupted

### Resetting the Application

To start fresh:
1. Stop the application
2. Delete these directories:
   - `uploads/`
   - `chroma_db/`
3. Restart the application

## Testing

Run the test script to verify core functionality:
```bash
python test_rag.py
```

This will check:
- Dependency imports
- Text processing functions

## Customization

### Changing the LLM

To use a different model:
1. Pull the model with Ollama: `ollama pull <model-name>`
2. Update the model name in `app.py` in the `ollama.generate()` call

### Adjusting Chunk Size

To change how documents are chunked:
1. Modify the `chunk_size` parameter in the `chunk_text()` function in `app.py`
2. Consider the trade-off between granularity and context

### Modifying Embedding Model

To use a different embedding model:
1. Update the model name in `app.py`
2. Install any required dependencies