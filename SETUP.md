# Setup Guide

## Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.9 or higher
- Node.js 16 or higher
- npm or yarn
- Ollama (for running the DeepSeek model locally)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd rag-document-assistant
```

### 2. Backend Setup

1. Create a Python virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **Linux/Mac**:
     ```bash
     source venv/bin/activate
     ```

3. Install backend dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```

4. Run database migrations:
   ```bash
   python backend/manage.py makemigrations
   python backend/manage.py migrate
   ```

### 3. Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install frontend dependencies:
   ```bash
   npm install
   ```

### 4. Ollama Setup

1. Install Ollama from [https://ollama.ai](https://ollama.ai)

2. Pull the DeepSeek R1 1.5B model:
   ```bash
   ollama pull deepseek-r1:1.5b
   ```

## Running the Application

### Option 1: Using Start Scripts (Recommended)

- **Windows**:
  ```bash
  start.bat
  ```

- **Linux/Mac**:
  ```bash
  chmod +x start.sh
  ./start.sh
  ```

### Option 2: Manual Start

1. Start the backend server:
   ```bash
   python backend/manage.py runserver
   ```

2. In a new terminal, start the frontend development server:
   ```bash
   cd frontend
   npm run dev
   ```

## Accessing the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/

## API Endpoints

- `POST /api/documents/upload` - Upload PDF documents
- `POST /api/query` - Query documents using RAG
- `GET /api/health` - Health check endpoint

## Usage

1. Upload PDF documents using the file upload interface
2. Ask questions in the chat interface
3. View sources and excerpts from the retrieved documents