from django.db import models
import os

def upload_to(instance, filename):
    return f'documents/{filename}'

class Document(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to=upload_to)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name

class DocumentChunk(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='chunks')
    content = models.TextField()
    page_number = models.IntegerField()
    embedding = models.TextField(blank=True, null=True)  # Store as JSON string
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.document.name} - Page {self.page_number}"

class ChatHistory(models.Model):
    query = models.TextField()
    response = models.TextField()
    sources = models.TextField()  # Store as JSON string
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Query: {self.query[:50]}..."