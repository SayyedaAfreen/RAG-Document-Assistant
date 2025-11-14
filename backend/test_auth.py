import requests
import json

# Test the authentication endpoints
def test_auth():
    base_url = "http://localhost:8000"
    
    # Test health check endpoint
    try:
        response = requests.get(f"{base_url}/api/health")
        print(f"Health check: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Health check failed: {e}")
    
    # Test login endpoint
    try:
        login_data = {
            "username": "admin",
            "password": "admin123"
        }
        response = requests.post(f"{base_url}/api/auth/login", json=login_data)
        print(f"Login response: {response.status_code}")
        print(f"Login content: {response.text}")
    except Exception as e:
        print(f"Login test failed: {e}")

if __name__ == "__main__":
    test_auth()