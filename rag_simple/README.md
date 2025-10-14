# Simple RAG Document Assistant

A minimal implementation of a Retrieval-Augmented Generation (RAG) system for answering questions about PDF documents.

## Features

- Upload PDF documents
- Ask questions about document content
- Get AI-generated answers with sources

## Requirements

- Python 3.9+
- Ollama (with DeepSeek model)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. Start Ollama and pull the DeepSeek model:
   ```bash
   ollama pull deepseek-r1:1.5b
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Upload a PDF and ask questions