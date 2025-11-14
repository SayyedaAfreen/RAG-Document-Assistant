# File Upload Error Troubleshooting Guide

This document provides steps to troubleshoot and resolve the "Error uploading files. Please try again." issue in the RAG Document Assistant application.

## Common Causes and Solutions

### 1. Server Not Running
**Symptom**: Upload fails immediately with no progress
**Solution**: 
- Ensure Django backend is running:
  ```bash
  cd c:\Users\QC\Desktop\Rag\backend
  python manage.py runserver
  ```
- Check server status:
  ```bash
  cd c:\Users\QC\Desktop\Rag\backend
  python check_server.py
  ```

### 2. Missing Directory Permissions
**Symptom**: Upload starts but fails during file saving
**Solution**:
- Ensure the application has write permissions to:
  - `c:\Users\QC\Desktop\Rag\backend\media\`
  - `c:\Users\QC\Desktop\Rag\backend\media\documents\`
- Create directories if they don't exist:
  ```bash
  mkdir c:\Users\QC\Desktop\Rag\backend\media
  mkdir c:\Users\QC\Desktop\Rag\backend\media\documents
  ```

### 3. Missing Python Dependencies
**Symptom**: Server crashes or returns 500 errors
**Solution**:
- Install required packages:
  ```bash
  pip install PyPDF2 sentence-transformers chromadb django-cors-headers python-dotenv google-generativeai
  ```

### 4. Database Issues
**Symptom**: Upload succeeds but documents don't appear in queries
**Solution**:
- Run database migrations:
  ```bash
  cd c:\Users\QC\Desktop\Rag\backend
  python manage.py makemigrations
  python manage.py migrate
  ```

### 5. Import Errors in Code
**Symptom**: Server logs show ImportError or NameError
**Solution**:
- We've already fixed missing imports in `views.py`:
  - Added `import re`
  - Added `import numpy as np`
  - Added `import PyPDF2`
  - Updated `generate_embeddings_fast` to use `utils.get_model()`

## Debugging Steps

### 1. Check Server Logs
Look for error messages in the Django server console when attempting to upload files.

### 2. Test with Simple File
Try uploading a small PDF file (less than 1MB) to isolate the issue.

### 3. Verify Network Connection
Ensure frontend can reach backend at `http://localhost:8000`.

### 4. Check Browser Console
Open browser developer tools (F12) and check the Network tab for detailed error information.

## Testing the Fix

### 1. Run the Test Scripts
```bash
cd c:\Users\QC\Desktop\Rag\backend
python test_file_upload.py
python check_server.py
```

### 2. Manual Verification
1. Start the Django server
2. Open the application in browser
3. Try uploading a small PDF file
4. Check server console for any error messages

## Additional Troubleshooting

### If Still Not Working:

1. **Clear Browser Cache**: Refresh the page with Ctrl+F5
2. **Restart Both Servers**: 
   - Stop Django server (Ctrl+C)
   - Restart Django server
3. **Check Firewall**: Ensure no firewall is blocking localhost connections
4. **Verify File Size Limits**: Ensure files are under 10MB
5. **Check Disk Space**: Ensure sufficient disk space is available

## Code Changes Made

We've implemented the following fixes:

1. **Fixed Missing Imports** in `views.py`:
   - Added `import re` for regular expressions
   - Added `import numpy as np` for numerical operations
   - Added `import PyPDF2` for PDF processing
   - Updated `generate_embeddings_fast` to use `utils.get_model()` for consistency

2. **Enhanced Error Handling**:
   - Added comprehensive try-catch blocks
   - Improved error logging with full tracebacks
   - Better error propagation from utility functions

3. **Improved Frontend-Backend Integration**:
   - Enhanced error messaging in FileUpload.jsx
   - Distinguished between server errors, network errors, and client-side validation issues

## Verification

After implementing these fixes, the file upload should work correctly:

1. User selects PDF files
2. Files upload successfully to the server
3. Documents are processed and stored in the database
4. Users can query the uploaded documents