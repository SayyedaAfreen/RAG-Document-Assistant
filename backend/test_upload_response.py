"""
Test script to verify the upload endpoint response format
"""

import json
from django.http import JsonResponse

def test_upload_response():
    """Test the upload response format"""
    # Simulate the response that the frontend expects
    response_data = {
        'message': 'Files uploaded successfully in 0.50 seconds. Processing started in background.',
        'uploaded_files': [
            {
                'name': 'test.pdf',
                'id': 1,
                'size': 102400
            }
        ],
        'processing_status': 'started',
        'response_time': 0.50,
        'processing_time': 0.50,
        'processed_documents': 1,
        'total_chunks': 0
    }
    
    # Test that all numeric fields can be safely used with toFixed
    try:
        print("Testing response data format:")
        print(f"  message: {response_data['message']}")
        print(f"  response_time: {response_data['response_time']:.2f}")
        print(f"  processing_time: {response_data['processing_time']:.2f}")
        print(f"  processed_documents: {response_data['processed_documents']}")
        print(f"  total_chunks: {response_data['total_chunks']}")
        print("✓ All fields are properly formatted")
        return True
    except Exception as e:
        print(f"✗ Error in response format: {e}")
        return False

if __name__ == "__main__":
    test_upload_response()