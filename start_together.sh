#!/bin/bash

echo "Starting RAG Document Assistant with integrated frontend and backend..."

echo "Building frontend..."
cd frontend
npm run build
if [ $? -ne 0 ]; then
    echo "Frontend build failed!"
    exit 1
fi
cd ..

echo "Starting Django backend server..."
cd backend
python manage.py runserver
if [ $? -ne 0 ]; then
    echo "Backend server failed to start!"
    exit 1
fi