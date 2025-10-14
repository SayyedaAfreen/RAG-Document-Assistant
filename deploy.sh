#!/bin/bash

echo "Deploying RAG Document Assistant - Single Server Mode"
echo "===================================================="

echo "Installing backend dependencies..."
cd backend
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Failed to install backend dependencies!"
    exit 1
fi
cd ..

echo "Building frontend..."
cd frontend
npm install
if [ $? -ne 0 ]; then
    echo "Failed to install frontend dependencies!"
    exit 1
fi

npm run build
if [ $? -ne 0 ]; then
    echo "Frontend build failed!"
    exit 1
fi
cd ..

echo "Copying frontend files..."
mkdir -p backend/staticfiles
cp -r frontend/dist/* backend/staticfiles/

echo "Collecting static files..."
cd backend
python manage.py collectstatic --noinput
if [ $? -ne 0 ]; then
    echo "Failed to collect static files!"
    exit 1
fi

echo "Running migrations..."
python manage.py makemigrations
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "Failed to run migrations!"
    exit 1
fi
cd ..

echo "Deployment completed successfully!"
echo "Starting server..."
echo "Access the application at: http://localhost:8000"
cd backend
python manage.py runserver 0.0.0.0:8000