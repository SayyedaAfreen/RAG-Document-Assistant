from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import Document, DocumentChunk
from .utils import extract_text_from_pdf, chunk_text, generate_embeddings
import os

class DocumentModelTest(TestCase):
    def test_document_creation(self):
        document = Document.objects.create(
            name="test.pdf",
            file="documents/test.pdf"
        )
        self.assertEqual(document.name, "test.pdf")
        self.assertFalse(document.processed)

class UtilsTest(TestCase):
    def setUp(self):
        # Create a simple test PDF file
        self.test_pdf_path = os.path.join(os.path.dirname(__file__), 'test_files', 'sample.pdf')
        os.makedirs(os.path.dirname(self.test_pdf_path), exist_ok=True)
        
        # For testing purposes, we'll skip actual PDF creation
        pass
    
    def test_chunk_text(self):
        text = "This is a sample text for testing chunking functionality. " * 20
        chunks = chunk_text(text, chunk_size=50, overlap=10)
        self.assertGreater(len(chunks), 0)
        # Check that chunks overlap correctly
        if len(chunks) > 1:
            # The beginning of the second chunk should match the end of the first chunk
            self.assertIn(chunks[0][-20:], chunks[1])
    
    def test_generate_embeddings(self):
        text = "This is a sample sentence for embedding generation."
        embedding = generate_embeddings(text)
        # Check that embedding is a numpy array with correct dimensions
        self.assertEqual(embedding.shape, (384,))  # all-MiniLM-L6-v2 produces 384-dim embeddings