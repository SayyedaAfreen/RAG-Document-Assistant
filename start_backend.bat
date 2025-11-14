@echo off
echo Starting RAG Document Assistant Backend Server...
echo ==============================================
echo.
echo The server will be available at http://127.0.0.1:8000
echo.
echo To stop the server, press Ctrl+C
echo.
echo Starting...
echo.
cd backend
python manage.py runserver
pause