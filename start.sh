#!/bin/bash

echo "Setting up RAG Document Assistant..."

# Create virtual environment for Python
echo "Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install backend dependencies
echo "Installing backend dependencies..."
pip install -r backend/requirements.txt

# Set up ChromaDB and process initial documents
echo "Initializing ChromaDB..."
python backend/manage.py makemigrations
python backend/manage.py migrate
python backend/manage.py collectstatic --noinput

# Start backend server in background
echo "Starting backend server..."
python backend/manage.py runserver 8000 &
BACKEND_PID=$!

# Install frontend dependencies
echo "Installing frontend dependencies..."
cd frontend
npm install

# Start frontend development server in background
echo "Starting frontend server..."
npm run dev &
FRONTEND_PID=$!

echo "Setup complete! Frontend running on http://localhost:5173, Backend running on http://localhost:8000"

# Trap SIGINT to kill background processes
trap "kill $BACKEND_PID $FRONTEND_PID; exit 1" INT

# Wait for background processes
wait $BACKEND_PID $FRONTEND_PID