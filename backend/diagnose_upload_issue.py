import os
import sys
import django
from django.conf import settings
from pathlib import Path

# Add the project directory to the Python path
project_dir = Path(__file__).resolve().parent
sys.path.append(str(project_dir.parent))

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rag_backend.settings')

def check_directories():
    """Check if required directories exist"""
    print("=== Checking Directories ===")
    
    # Check base directory
    base_dir = project_dir
    print(f"Base directory: {base_dir}")
    
    # Check media directory
    media_dir = base_dir / "media"
    if media_dir.exists():
        print(f"✓ Media directory exists: {media_dir}")
    else:
        print(f"✗ Media directory missing: {media_dir}")
        try:
            media_dir.mkdir(parents=True, exist_ok=True)
            print(f"  Created media directory: {media_dir}")
        except Exception as e:
            print(f"  Error creating media directory: {e}")
    
    # Check documents directory
    documents_dir = media_dir / "documents"
    if documents_dir.exists():
        print(f"✓ Documents directory exists: {documents_dir}")
    else:
        print(f"✗ Documents directory missing: {documents_dir}")
        try:
            documents_dir.mkdir(parents=True, exist_ok=True)
            print(f"  Created documents directory: {documents_dir}")
        except Exception as e:
            print(f"  Error creating documents directory: {e}")
    
    # Check permissions
    try:
        test_file = documents_dir / "permission_test.txt"
        with open(test_file, "w") as f:
            f.write("test")
        test_file.unlink()
        print("✓ Directory permissions OK")
    except Exception as e:
        print(f"✗ Directory permission error: {e}")

def check_django_setup():
    """Check Django setup"""
    print("\n=== Checking Django Setup ===")
    
    try:
        # Setup Django
        django.setup()
        print("✓ Django setup successful")
        
        # Check if models can be imported
        from documents.models import Document
        print("✓ Document model imported successfully")
        
        # Check database connection
        doc_count = Document.objects.count()
        print(f"✓ Database connection OK - {doc_count} documents in database")
        
    except Exception as e:
        print(f"✗ Django setup error: {e}")

def check_settings():
    """Check Django settings"""
    print("\n=== Checking Django Settings ===")
    
    try:
        print(f"Media root: {settings.MEDIA_ROOT}")
        print(f"Media URL: {settings.MEDIA_URL}")
        print(f"Static root: {settings.STATIC_ROOT}")
        print(f"Static URL: {settings.STATIC_URL}")
        print("✓ Django settings loaded successfully")
    except Exception as e:
        print(f"✗ Django settings error: {e}")

def check_imports():
    """Check if required modules can be imported"""
    print("\n=== Checking Python Imports ===")
    
    modules = [
        "PyPDF2",
        "sentence_transformers",
        "chromadb",
        "numpy",
        "ollama",
        "google.generativeai"
    ]
    
    for module in modules:
        try:
            __import__(module)
            print(f"✓ {module} imported successfully")
        except ImportError as e:
            print(f"✗ {module} import error: {e}")
        except Exception as e:
            print(f"✗ {module} error: {e}")

def check_urls():
    """Check if URLs are properly configured"""
    print("\n=== Checking URL Configuration ===")
    
    try:
        from documents import urls
        print("✓ URLs module loaded successfully")
        
        # Print URL patterns
        print("URL patterns:")
        for pattern in urls.urlpatterns:
            print(f"  {pattern.pattern} -> {pattern.callback}")
    except Exception as e:
        print(f"✗ URL configuration error: {e}")

def main():
    """Main diagnostic function"""
    print("RAG Document Assistant - Upload Issue Diagnostic")
    print("=" * 50)
    
    check_directories()
    check_django_setup()
    check_settings()
    check_imports()
    check_urls()
    
    print("\n=== Diagnostic Complete ===")
    print("Check the output above for any errors (marked with ✗)")
    print("Fix any identified issues and try uploading files again")

if __name__ == "__main__":
    main()