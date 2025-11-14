@echo off
echo RAG Document Assistant - Integrated Version
echo ==========================================
echo.

REM Check if we're in the right directory
if not exist "backend\manage.py" (
    echo Error: backend directory not found!
    echo Please run this script from the project root directory.
    pause
    exit /b 1
)

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
)

REM Install/update dependencies
echo Installing/Updating Python dependencies...
cd backend
pip install -r requirements.txt
cd ..

if exist "frontend\node_modules" (
    echo Frontend dependencies already installed.
) else (
    echo Installing frontend dependencies...
    cd frontend
    npm install
    cd ..
)

REM Build and deploy the integrated application
echo Building and deploying the application...
python deploy_integration.py

if %errorlevel% neq 0 (
    echo Deployment failed!
    pause
    exit /b %errorlevel%
)

REM Start the server
echo Starting the server...
echo The application will be available at http://127.0.0.1:8000/
echo Press Ctrl+C to stop the server.
cd backend
python manage.py runserver

pause