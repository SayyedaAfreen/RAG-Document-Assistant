#!/bin/bash

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Starting RAG Document Assistant..."
echo "Make sure Ollama is running and the deepseek-r1:1.5b model is pulled"
python app.py