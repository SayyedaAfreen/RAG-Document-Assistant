import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure the API key
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    print("Error: GOOGLE_API_KEY not found in environment variables")
    exit(1)

genai.configure(api_key=api_key)

# Test the Gemini model
try:
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content("What is the capital of France?")
    print("Gemini response:", response.text)
    print("Gemini integration is working correctly!")
except Exception as e:
    print(f"Error testing Gemini: {e}")