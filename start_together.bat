@echo off
echo Starting RAG Document Assistant with integrated frontend and backend...

echo Building frontend...
cd frontend
call npm run build
if %errorlevel% neq 0 (
    echo Frontend build failed!
    exit /b %errorlevel%
)
cd ..

echo Starting Django backend server...
cd backend
python manage.py runserver
if %errorlevel% neq 0 (
    echo Backend server failed to start!
    exit /b %errorlevel%
)