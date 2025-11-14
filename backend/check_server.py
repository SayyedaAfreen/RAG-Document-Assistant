import requests
import time

def check_server():
    """Check if the Django server is running"""
    try:
        print("Checking if Django server is running...")
        response = requests.get('http://localhost:8000/api/health', timeout=5)
        if response.status_code == 200:
            print("✓ Django server is running")
            print(f"Health check response: {response.json()}")
            return True
        else:
            print(f"✗ Django server returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Django server is not running or not accessible")
        return False
    except requests.exceptions.Timeout:
        print("✗ Django server request timed out")
        return False
    except Exception as e:
        print(f"✗ Error checking server: {str(e)}")
        return False

def check_upload_endpoint():
    """Check if the upload endpoint exists"""
    try:
        print("Checking upload endpoint...")
        response = requests.options('http://localhost:8000/api/documents/upload', timeout=5)
        print(f"Upload endpoint status: {response.status_code}")
        if 'Allow' in response.headers:
            print(f"Allowed methods: {response.headers['Allow']}")
        return True
    except Exception as e:
        print(f"Error checking upload endpoint: {str(e)}")
        return False

if __name__ == "__main__":
    print("=== Server Health Check ===")
    server_ok = check_server()
    if server_ok:
        check_upload_endpoint()
    else:
        print("Please start the Django server:")
        print("  cd c:\\Users\\QC\\Desktop\\Rag\\backend")
        print("  python manage.py runserver")