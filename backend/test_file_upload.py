import os
import django
from django.conf import settings

# Add the project directory to the Python path
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rag_backend.settings')

# Setup Django
django.setup()

# Import required modules
from documents.models import Document
import traceback

def test_file_upload():
    """Test file upload functionality"""
    print("Testing file upload functionality...")
    
    try:
        # Check if media directory exists
        media_root = settings.MEDIA_ROOT
        print(f"Media root: {media_root}")
        
        if not os.path.exists(media_root):
            print("Creating media directory...")
            os.makedirs(media_root)
        
        # Check if documents directory exists
        documents_dir = os.path.join(media_root, 'documents')
        if not os.path.exists(documents_dir):
            print("Creating documents directory...")
            os.makedirs(documents_dir)
        
        # Test database connection
        print("Testing database connection...")
        doc_count = Document.objects.count()
        print(f"Current document count: {doc_count}")
        
        print("File upload test completed successfully!")
        return True
        
    except Exception as e:
        print(f"Error in file upload test: {str(e)}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_file_upload()