#!/usr/bin/env python3
"""
Deployment script for RAG Document Assistant - Single Server Mode
"""
import os
import subprocess
import sys
import time

def install_backend_dependencies():
    """Install backend dependencies"""
    print("Installing backend dependencies...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'backend/requirements.txt'], check=True)
        print("Backend dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to install backend dependencies: {e}")
        return False

def build_frontend():
    """Build the frontend"""
    print("Building frontend...")
    try:
        # Import the build script
        import build_frontend
        return build_frontend.build_frontend()
    except Exception as e:
        print(f"Failed to build frontend: {e}")
        return False

def collect_static():
    """Collect static files"""
    print("Collecting static files...")
    try:
        backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
        subprocess.run([sys.executable, 'manage.py', 'collectstatic', '--noinput'], cwd=backend_dir, check=True)
        print("Static files collected successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to collect static files: {e}")
        return False

def run_migrations():
    """Run Django migrations"""
    print("Running database migrations...")
    try:
        backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
        subprocess.run([sys.executable, 'manage.py', 'makemigrations'], cwd=backend_dir, check=True)
        subprocess.run([sys.executable, 'manage.py', 'migrate'], cwd=backend_dir, check=True)
        print("Database migrations completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to run migrations: {e}")
        return False

def start_server():
    """Start the Django server"""
    print("Starting Django server...")
    print("Access the application at: http://localhost:8000")
    try:
        backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
        subprocess.run([sys.executable, 'manage.py', 'runserver', '0.0.0.0:8000'], cwd=backend_dir)
    except KeyboardInterrupt:
        print("Server stopped.")
    except Exception as e:
        print(f"Failed to start server: {e}")

def main():
    """Main deployment function"""
    print("Deploying RAG Document Assistant - Single Server Mode")
    print("=" * 50)
    
    # Install backend dependencies
    if not install_backend_dependencies():
        print("Failed to install backend dependencies. Exiting.")
        sys.exit(1)
    
    # Build frontend
    if not build_frontend():
        print("Failed to build frontend. Exiting.")
        sys.exit(1)
    
    # Collect static files
    if not collect_static():
        print("Failed to collect static files. Exiting.")
        sys.exit(1)
    
    # Run migrations
    if not run_migrations():
        print("Failed to run migrations. Exiting.")
        sys.exit(1)
    
    print("\nDeployment completed successfully!")
    print("Starting server...")
    time.sleep(2)
    
    # Start server
    start_server()

if __name__ == "__main__":
    main()