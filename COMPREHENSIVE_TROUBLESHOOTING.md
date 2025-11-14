# Comprehensive File Upload Troubleshooting Guide

This guide will help you diagnose and fix the "Error uploading files. Please try again." issue in your RAG Document Assistant application.

## Common Issues and Solutions

### 1. Server Not Running
The Django backend server must be running for file uploads to work.

**Check if server is running:**
```bash
# In one terminal, start the server:
cd c:\Users\QC\Desktop\Rag\backend
python manage.py runserver

# In another terminal, check if it's accessible:
curl http://localhost:8000/api/health
```

**Expected response:**
```json
{"status": "ok"}
```

### 2. Missing Media Directories
The application needs media directories to store uploaded files.

**Create required directories:**
```bash
cd c:\Users\QC\Desktop\Rag\backend
mkdir media
mkdir media\documents
```

**Or run the setup script:**
```bash
cd c:\Users\QC\Desktop\Rag\backend
python setup_directories.py
```

### 3. Database Issues
The application needs a properly configured database.

**Run migrations:**
```bash
cd c:\Users\QC\Desktop\Rag\backend
python manage.py makemigrations
python manage.py migrate
```

### 4. Missing Python Dependencies
Ensure all required packages are installed:

```bash
pip install PyPDF2 sentence-transformers chromadb django-cors-headers python-dotenv google-generativeai
```

## Diagnostic Steps

### 1. Run the Diagnostic Script
```bash
cd c:\Users\QC\Desktop\Rag\backend
python diagnose_upload_issue.py
```

### 2. Check Browser Console
Open browser developer tools (F12) and check:
- Network tab for upload request details
- Console tab for JavaScript errors

### 3. Check Server Logs
Look for error messages in the Django server console when attempting to upload files.

## Code Fixes Applied

### views.py Fixes
We've already fixed several issues in `views.py`:

1. **Missing Imports:**
   - Added `import re` for regular expressions
   - Added `import numpy as np` for numerical operations
   - Added `import PyPDF2` for PDF processing

2. **Model Import Fix:**
   - Updated `generate_embeddings_fast` to use `utils.get_model()` for consistency

3. **Enhanced Error Handling:**
   - Added comprehensive try-catch blocks
   - Improved error logging with full tracebacks

## Manual Verification Steps

### 1. Start the Backend Server
```bash
cd c:\Users\QC\Desktop\Rag\backend
python manage.py runserver
```

### 2. Start the Frontend Server
```bash
cd c:\Users\QC\Desktop\Rag\frontend
npm run dev
```

### 3. Test Upload with a Small File
- Open browser to `http://localhost:5173`
- Navigate to upload page
- Try uploading a small PDF file (< 1MB)

## If Issues Persist

### 1. Check Firewall Settings
Ensure Windows Firewall isn't blocking localhost connections.

### 2. Verify Port Availability
Make sure ports 8000 (Django) and 5173 (Vite) are not being used by other applications.

### 3. Clear Browser Cache
Refresh the page with Ctrl+F5 to ensure you're using the latest code.

### 4. Check File Size Limits
Ensure files are under the 10MB limit specified in the upload component.

## Additional Debugging

### Create a Test Upload Script
```python
# test_upload.py
import requests

# Test health endpoint
response = requests.get('http://localhost:8000/api/health')
print(f"Health check: {response.status_code} - {response.json()}")

# Test upload endpoint options
response = requests.options('http://localhost:8000/api/documents/upload')
print(f"Upload endpoint: {response.status_code}")
print(f"Allowed methods: {response.headers.get('Allow', 'Not specified')}")
```

## Common Error Messages and Solutions

### "Connection Refused"
- Ensure Django server is running on port 8000
- Check if any firewall is blocking the connection

### "500 Internal Server Error"
- Check Django server console for detailed error messages
- Ensure all Python dependencies are installed
- Verify database migrations are up to date

### "404 Not Found"
- Verify the upload endpoint URL is correct: `/api/documents/upload`
- Check `urls.py` configuration

### "400 Bad Request"
- Check if files are being sent correctly from frontend
- Verify file format (PDF only) and size limits

## Final Verification

After implementing all fixes:

1. Both frontend and backend servers are running
2. Media directories exist and are writable
3. Database is properly configured
4. All dependencies are installed
5. No firewall blocking localhost connections

The file upload should now work correctly.