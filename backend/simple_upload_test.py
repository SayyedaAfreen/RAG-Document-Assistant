"""
Simple File Upload Test Endpoint

This creates a minimal upload endpoint to test basic file upload functionality.
"""

import os
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from .models import Document
import traceback

@csrf_exempt
@require_http_methods(["POST"])
def simple_upload_test(request):
    """
    Simple file upload test endpoint
    """
    try:
        print("Simple upload test endpoint called")
        
        # Get files from request
        files = request.FILES.getlist('files')
        print(f"Received {len(files)} files")
        
        if not files:
            return JsonResponse({'error': 'No files provided'}, status=400)
        
        # Process each file
        saved_files = []
        for file in files:
            if file.name.endswith('.pdf'):
                print(f"Processing file: {file.name}")
                
                # Read file content
                file_content = file.read()
                print(f"File size: {len(file_content)} bytes")
                
                # Save file
                file_name = default_storage.save(f"documents/{file.name}", ContentFile(file_content))
                print(f"File saved as: {file_name}")
                
                # Create document record
                doc = Document.objects.create(
                    name=file.name,
                    file=file_name
                )
                print(f"Document record created with ID: {doc.id}")
                
                saved_files.append({
                    'name': file.name,
                    'id': doc.id,
                    'size': len(file_content)
                })
            else:
                print(f"Skipping non-PDF file: {file.name}")
        
        return JsonResponse({
            'message': f'Successfully uploaded {len(saved_files)} files',
            'uploaded_files': saved_files
        })
        
    except Exception as e:
        error_traceback = traceback.format_exc()
        print(f"Upload error: {str(e)}")
        print(f"Traceback: {error_traceback}")
        return JsonResponse({
            'error': str(e),
            'traceback': error_traceback
        }, status=500)

# Test function to verify setup
def test_setup():
    """Test if directories and permissions are set up correctly"""
    try:
        # Check media directory
        media_root = settings.MEDIA_ROOT
        print(f"Media root: {media_root}")
        
        # Check if media directory exists
        if not os.path.exists(media_root):
            print("Creating media directory...")
            os.makedirs(media_root)
        
        # Check documents directory
        documents_dir = os.path.join(media_root, 'documents')
        if not os.path.exists(documents_dir):
            print("Creating documents directory...")
            os.makedirs(documents_dir)
        
        # Test write permissions
        test_file = os.path.join(documents_dir, 'test.txt')
        with open(test_file, 'w') as f:
            f.write('test')
        os.remove(test_file)
        print("Write permissions OK")
        
        return True
    except Exception as e:
        print(f"Setup test failed: {e}")
        return False

if __name__ == "__main__":
    # Run setup test when script is executed directly
    test_setup()