#!/usr/bin/env python3
"""
Script to build and deploy the integrated frontend and backend
"""
import os
import subprocess
import sys
import shutil
import platform

def build_and_deploy():
    """Build the frontend and deploy the integrated application"""
    print("Building and deploying RAG Document Assistant...")
    
    # Get the project root directory
    project_root = os.path.dirname(os.path.abspath(__file__))
    frontend_dir = os.path.join(project_root, 'frontend')
    backend_dir = os.path.join(project_root, 'backend')
    static_dir = os.path.join(backend_dir, 'staticfiles')
    
    # Step 1: Build the frontend
    print("Step 1: Building frontend...")
    try:
        # Use shell=True on Windows to handle npm command properly
        if platform.system() == "Windows":
            result = subprocess.run('npm run build', cwd=frontend_dir, check=True, capture_output=True, text=True, shell=True)
        else:
            result = subprocess.run(['npm', 'run', 'build'], cwd=frontend_dir, check=True, capture_output=True, text=True)
        print("Frontend build completed successfully!")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Frontend build failed: {e}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError as e:
        print(f"npm command not found: {e}")
        print("Please ensure Node.js and npm are installed and in your PATH.")
        return False
    
    # Step 2: Copy built files to Django static directory
    print("Step 2: Copying frontend files to static directory...")
    dist_dir = os.path.join(frontend_dir, 'dist')
    
    # Check if dist directory exists
    if not os.path.exists(dist_dir):
        print(f"Error: Dist directory not found at {dist_dir}")
        return False
    
    # Create static directory if it doesn't exist
    os.makedirs(static_dir, exist_ok=True)
    
    # Remove existing static files
    if os.path.exists(static_dir):
        shutil.rmtree(static_dir)
    
    # Copy new build
    shutil.copytree(dist_dir, static_dir)
    print(f"Frontend files copied to {static_dir}")
    
    # Step 3: Run Django collectstatic
    print("Step 3: Collecting static files...")
    try:
        if platform.system() == "Windows":
            result = subprocess.run(f'{sys.executable} manage.py collectstatic --noinput --clear', 
                                  cwd=backend_dir, check=True, capture_output=True, text=True, shell=True)
        else:
            result = subprocess.run([sys.executable, 'manage.py', 'collectstatic', '--noinput', '--clear'], 
                                  cwd=backend_dir, check=True, capture_output=True, text=True)
        print("Static files collected successfully!")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Failed to collect static files: {e}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError as e:
        print(f"Django manage.py not found: {e}")
        return False
    
    print("Deployment completed successfully!")
    print("You can now run the Django server with: python manage.py runserver")
    print("The application will be available at http://127.0.0.1:8000/")
    return True

def main():
    """Main function"""
    print("RAG Document Assistant - Integrated Deployment")
    print("=" * 50)
    
    if build_and_deploy():
        print("\n" + "=" * 50)
        print("Deployment successful!")
        print("To run the application:")
        print("1. Navigate to the backend directory: cd backend")
        print("2. Start the server: python manage.py runserver")
        print("3. Visit http://127.0.0.1:8000/ in your browser")
    else:
        print("\n" + "=" * 50)
        print("Deployment failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()