@echo off
echo Starting RAG Document Assistant - Full Application
echo ================================================
echo.
echo This will start both the backend server and frontend development server.
echo.
echo Backend Server:  http://127.0.0.1:8000
echo Frontend Server: http://localhost:5173
echo.
echo Press Ctrl+C to stop both servers.
echo.

REM Start backend server in background
start "Backend Server" /min cmd /c "cd backend && python manage.py runserver"

REM Start frontend development server
cd frontend
npm run dev

echo.
echo Application stopped.
pause