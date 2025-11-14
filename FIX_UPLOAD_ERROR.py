"""
RAG Document Assistant - File Upload Error Fix Script

This script addresses the "Error uploading files. Please try again." issue by:
1. Creating required directories
2. Checking permissions
3. Verifying Django setup
4. Providing troubleshooting steps
"""

import os
import sys
from pathlib import Path

def fix_upload_error():
    """Fix file upload error by ensuring proper setup"""
    print("=== RAG Document Assistant - File Upload Error Fix ===\n")
    
    # 1. Create required directories
    print("1. Creating required directories...")
    base_dir = Path(__file__).resolve().parent / "backend"
    
    # If we're already in backend directory
    if Path.cwd().name == "backend":
        base_dir = Path.cwd()
    
    media_dir = base_dir / "media"
    documents_dir = media_dir / "documents"
    
    try:
        # Create media directory
        media_dir.mkdir(parents=True, exist_ok=True)
        print(f"   ✓ Created media directory: {media_dir}")
        
        # Create documents directory
        documents_dir.mkdir(parents=True, exist_ok=True)
        print(f"   ✓ Created documents directory: {documents_dir}")
    except Exception as e:
        print(f"   ✗ Error creating directories: {e}")
        return False
    
    # 2. Test write permissions
    print("\n2. Testing write permissions...")
    try:
        test_file = documents_dir / "permission_test.txt"
        with open(test_file, "w") as f:
            f.write("test")
        test_file.unlink()
        print("   ✓ Write permissions OK")
    except Exception as e:
        print(f"   ✗ Write permission error: {e}")
        return False
    
    # 3. Check if required files exist
    print("\n3. Checking required files...")
    required_files = [
        base_dir / "manage.py",
        base_dir / "documents" / "views.py",
        base_dir / "documents" / "models.py"
    ]
    
    for file_path in required_files:
        if file_path.exists():
            print(f"   ✓ {file_path.name} exists")
        else:
            print(f"   ✗ {file_path.name} missing")
    
    # 4. Provide troubleshooting steps
    print("\n=== Troubleshooting Steps ===")
    print("1. Start the Django server:")
    print("   cd c:\\Users\\QC\\Desktop\\Rag\\backend")
    print("   python manage.py runserver")
    print()
    print("2. In a new terminal, start the frontend:")
    print("   cd c:\\Users\\QC\\Desktop\\Rag\\frontend")
    print("   npm run dev")
    print()
    print("3. Open browser to http://localhost:5173")
    print("4. Try uploading a small PDF file (< 1MB)")
    print()
    print("=== If Issues Persist ===")
    print("- Check browser console (F12) for detailed error messages")
    print("- Verify ports 8000 and 5173 are not blocked by firewall")
    print("- Ensure all Python dependencies are installed:")
    print("  pip install PyPDF2 sentence-transformers chromadb django-cors-headers")
    print("- Run database migrations if needed:")
    print("  python manage.py migrate")
    
    print("\n=== Fix Complete ===")
    print("Directories are ready for file uploads!")
    return True

if __name__ == "__main__":
    try:
        success = fix_upload_error()
        if success:
            print("\n✓ File upload fix completed successfully!")
        else:
            print("\n✗ File upload fix encountered errors!")
            sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)