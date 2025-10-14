from django.contrib import admin
from .models import Document, DocumentChunk, ChatHistory

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'uploaded_at', 'processed')
    list_filter = ('processed', 'uploaded_at')
    search_fields = ('name',)

@admin.register(DocumentChunk)
class DocumentChunkAdmin(admin.ModelAdmin):
    list_display = ('document', 'page_number', 'created_at')
    list_filter = ('document', 'page_number', 'created_at')
    search_fields = ('content',)

@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ('query', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('query', 'response')