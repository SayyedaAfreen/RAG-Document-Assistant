#!/usr/bin/env python3
"""
Script to build frontend and start backend server together
"""
import os
import subprocess
import sys
import time
import threading

def build_frontend():
    """Build the frontend application"""
    print("Building frontend...")
    try:
        # Change to frontend directory and build
        frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
        result = subprocess.run(['npm', 'run', 'build'], cwd=frontend_dir, check=True, 
                              capture_output=True, text=True)
        print("Frontend build completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Frontend build failed: {e}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("npm not found. Please make sure Node.js is installed.")
        return False

def start_backend():
    """Start the Django backend server"""
    print("Starting backend server...")
    try:
        # Change to backend directory and start server
        backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
        subprocess.run(['python', 'manage.py', 'runserver'], cwd=backend_dir)
    except KeyboardInterrupt:
        print("Backend server stopped.")
    except Exception as e:
        print(f"Failed to start backend server: {e}")

def main():
    """Main function to build frontend and start backend"""
    print("Starting RAG Document Assistant with integrated frontend and backend...")
    
    # Build frontend first
    if not build_frontend():
        print("Failed to build frontend. Exiting.")
        sys.exit(1)
    
    # Start backend server
    print("Starting Django server...")
    print("Access the application at: http://localhost:8000")
    start_backend()

if __name__ == "__main__":
    main()