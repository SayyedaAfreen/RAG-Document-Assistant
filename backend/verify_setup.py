import os
from pathlib import Path

def verify_setup():
    """Verify and create necessary directories for file upload"""
    print("Verifying RAG Document Assistant setup...")
    
    # Get current directory
    current_dir = Path.cwd()
    print(f"Current directory: {current_dir}")
    
    # Check if we're in the backend directory
    if current_dir.name != "backend":
        print("Please run this script from the backend directory")
        return False
    
    # Check media directory
    media_dir = current_dir / "media"
    if not media_dir.exists():
        print("Creating media directory...")
        media_dir.mkdir(parents=True, exist_ok=True)
    else:
        print("✓ Media directory exists")
    
    # Check documents directory
    documents_dir = media_dir / "documents"
    if not documents_dir.exists():
        print("Creating documents directory...")
        documents_dir.mkdir(parents=True, exist_ok=True)
    else:
        print("✓ Documents directory exists")
    
    # Test write permissions
    try:
        test_file = documents_dir / "test_write.txt"
        with open(test_file, "w") as f:
            f.write("test")
        test_file.unlink()
        print("✓ Write permissions OK")
    except Exception as e:
        print(f"✗ Write permission error: {e}")
        return False
    
    print("\nSetup verification complete!")
    print("Directories are ready for file uploads.")
    return True

if __name__ == "__main__":
    verify_setup()