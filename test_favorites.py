import requests
import json

# Test the favorites and recent searches functionality
base_url = "http://127.0.0.1:8000/api"

# First, let's login to get a session
login_data = {
    "username": "testuser",
    "password": "testpassword"
}

# Since we can't actually login in this script, let's test the endpoints directly
# and see what errors we get

print("Testing favorites and recent searches endpoints...")

# Test adding a favorite
try:
    favorite_data = {
        "query": "What is the main topic of this document?"
    }
    
    response = requests.post(f"{base_url}/favorites/add", json=favorite_data)
    print(f"Add favorite response: {response.status_code}")
    print(f"Response content: {response.text}")
except Exception as e:
    print(f"Error adding favorite: {e}")

# Test getting favorites
try:
    response = requests.get(f"{base_url}/favorites")
    print(f"\nGet favorites response: {response.status_code}")
    print(f"Response content: {response.text}")
except Exception as e:
    print(f"Error getting favorites: {e}")

# Test adding a recent search
try:
    recent_data = {
        "query": "Summarize the key points"
    }
    
    response = requests.post(f"{base_url}/recent/add", json=recent_data)
    print(f"\nAdd recent search response: {response.status_code}")
    print(f"Response content: {response.text}")
except Exception as e:
    print(f"Error adding recent search: {e}")

# Test getting recent searches
try:
    response = requests.get(f"{base_url}/recent")
    print(f"\nGet recent searches response: {response.status_code}")
    print(f"Response content: {response.text}")
except Exception as e:
    print(f"Error getting recent searches: {e}")