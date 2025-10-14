@echo off
echo Setting up RAG Document Assistant...

REM Create virtual environment for Python
echo Creating Python virtual environment...
python -m venv venv
call venv\Scripts\activate

REM Install backend dependencies
echo Installing backend dependencies...
pip install -r backend\requirements.txt

REM Set up ChromaDB and process initial documents
echo Initializing ChromaDB...
python backend\manage.py makemigrations
python backend\manage.py migrate
python backend\manage.py collectstatic --noinput

REM Start backend server
echo Starting backend server...
start /b python backend\manage.py runserver 8000

REM Install frontend dependencies
echo Installing frontend dependencies...
cd frontend
npm install

REM Start frontend development server
echo Starting frontend server...
start /b npm run dev

echo Setup complete! Frontend running on http://localhost:5173, Backend running on http://localhost:8000
pause