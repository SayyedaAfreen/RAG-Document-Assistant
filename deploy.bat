@echo off
echo Deploying RAG Document Assistant - Single Server Mode
echo ====================================================

echo Installing backend dependencies...
cd backend
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install backend dependencies!
    exit /b %errorlevel%
)
cd ..

echo Building frontend...
cd frontend
call npm install
if %errorlevel% neq 0 (
    echo Failed to install frontend dependencies!
    exit /b %errorlevel%
)

call npm run build
if %errorlevel% neq 0 (
    echo Frontend build failed!
    exit /b %errorlevel%
)
cd ..

echo Copying frontend files...
xcopy /E /Y /I frontend\dist backend\staticfiles\

echo Collecting static files...
cd backend
python manage.py collectstatic --noinput
if %errorlevel% neq 0 (
    echo Failed to collect static files!
    exit /b %errorlevel%
)

echo Running migrations...
python manage.py makemigrations
python manage.py migrate
if %errorlevel% neq 0 (
    echo Failed to run migrations!
    exit /b %errorlevel%
)
cd ..

echo Deployment completed successfully!
echo Starting server...
echo Access the application at: http://localhost:8000
cd backend
python manage.py runserver 0.0.0.0:8000