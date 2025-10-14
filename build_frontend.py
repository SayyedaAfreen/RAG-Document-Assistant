#!/usr/bin/env python3
"""
Script to build the frontend and prepare it for serving from Django
"""
import os
import subprocess
import sys
import shutil

def build_frontend():
    """Build the React frontend and copy files to Django static directory"""
    print("Building frontend...")
    
    # Change to frontend directory
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
    
    # Check if node_modules exists, if not install dependencies
    node_modules_path = os.path.join(frontend_dir, 'node_modules')
    if not os.path.exists(node_modules_path):
        print("Installing frontend dependencies...")
        try:
            result = subprocess.run(['npm', 'install'], cwd=frontend_dir, check=True, capture_output=True, text=True)
            print("Frontend dependencies installed successfully!")
            print(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"Failed to install frontend dependencies: {e}")
            print(f"Error output: {e.stderr}")
            return False
    
    # Build the frontend
    try:
        result = subprocess.run(['npm', 'run', 'build'], cwd=frontend_dir, check=True, capture_output=True, text=True)
        print("Frontend build completed successfully!")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Frontend build failed: {e}")
        print(f"Error output: {e.stderr}")
        return False
    
    # Copy built files to Django static directory
    dist_dir = os.path.join(frontend_dir, 'dist')
    static_dir = os.path.join(os.path.dirname(__file__), 'backend', 'staticfiles')
    
    # Create static directory if it doesn't exist
    os.makedirs(static_dir, exist_ok=True)
    
    # Remove existing static files
    if os.path.exists(static_dir):
        shutil.rmtree(static_dir)
    
    # Copy new build
    shutil.copytree(dist_dir, static_dir)
    print(f"Frontend files copied to {static_dir}")
    
    return True

def collect_static():
    """Run Django's collectstatic command"""
    print("Collecting static files...")
    try:
        backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
        result = subprocess.run([sys.executable, 'manage.py', 'collectstatic', '--noinput'], cwd=backend_dir, check=True, capture_output=True, text=True)
        print("Static files collected successfully!")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to collect static files: {e}")
        print(f"Error output: {e.stderr}")
        return False

def main():
    """Main function to build frontend and collect static files"""
    print("Preparing RAG Document Assistant for single-server deployment...")
    
    # Build frontend
    if not build_frontend():
        print("Failed to build frontend. Exiting.")
        sys.exit(1)
    
    # Collect static files
    if not collect_static():
        print("Failed to collect static files. Exiting.")
        sys.exit(1)
    
    print("Build process completed successfully!")
    print("You can now run the Django server to serve both frontend and backend.")

if __name__ == "__main__":
    main()