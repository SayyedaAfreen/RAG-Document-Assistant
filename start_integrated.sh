#!/bin/bash

echo "RAG Document Assistant - Integrated Version"
echo "=========================================="
echo

# Check if we're in the right directory
if [ ! -f "backend/manage.py" ]; then
    echo "Error: backend directory not found!"
    echo "Please run this script from the project root directory."
    exit 1
fi

# Activate virtual environment if it exists
if [ -f "venv/bin/activate" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

# Install/update dependencies
echo "Installing/Updating Python dependencies..."
cd backend
pip install -r requirements.txt
cd ..

if [ -d "frontend/node_modules" ]; then
    echo "Frontend dependencies already installed."
else
    echo "Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
fi

# Build and deploy the integrated application
echo "Building and deploying the application..."
python deploy_integration.py

if [ $? -ne 0 ]; then
    echo "Deployment failed!"
    exit 1
fi

# Start the server
echo "Starting the server..."
echo "The application will be available at http://127.0.0.1:8000/"
echo "Press Ctrl+C to stop the server."
cd backend
python manage.py runserver