import os
from pathlib import Path

def setup_directories():
    """Setup required directories for the application"""
    # Get the base directory
    base_dir = Path(__file__).resolve().parent
    
    # Create media directory
    media_dir = base_dir / "media"
    if not media_dir.exists():
        print(f"Creating media directory: {media_dir}")
        media_dir.mkdir(parents=True, exist_ok=True)
    else:
        print(f"Media directory already exists: {media_dir}")
    
    # Create documents directory inside media
    documents_dir = media_dir / "documents"
    if not documents_dir.exists():
        print(f"Creating documents directory: {documents_dir}")
        documents_dir.mkdir(parents=True, exist_ok=True)
    else:
        print(f"Documents directory already exists: {documents_dir}")
    
    # Check permissions
    try:
        # Try to create a test file
        test_file = documents_dir / "test.txt"
        with open(test_file, "w") as f:
            f.write("test")
        # Remove the test file
        test_file.unlink()
        print("Directory permissions are OK")
    except Exception as e:
        print(f"Directory permission error: {e}")
    
    print("Directory setup completed!")

if __name__ == "__main__":
    setup_directories()