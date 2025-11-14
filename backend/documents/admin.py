from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import Document, DocumentChunk, ChatHistory, FavoriteQuery, RecentSearch

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'uploaded_at', 'processed')
    list_filter = ('processed', 'uploaded_at')
    search_fields = ('name',)
    readonly_fields = ('uploaded_at',)
    list_per_page = 25

@admin.register(DocumentChunk)
class DocumentChunkAdmin(admin.ModelAdmin):
    list_display = ('document', 'page_number', 'created_at', 'get_content_preview')
    list_filter = ('document', 'page_number', 'created_at')
    search_fields = ('content', 'document__name')
    readonly_fields = ('created_at',)
    list_per_page = 50
    
    def get_content_preview(self, obj):
        return obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
    get_content_preview.short_description = 'Content Preview'

@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ('query_preview', 'created_at', 'get_response_preview')
    list_filter = ('created_at',)
    search_fields = ('query', 'response')
    readonly_fields = ('created_at',)
    list_per_page = 25
    
    def query_preview(self, obj):
        return obj.query[:50] + '...' if len(obj.query) > 50 else obj.query
    query_preview.short_description = 'Query'
    
    def get_response_preview(self, obj):
        return obj.response[:100] + '...' if len(obj.response) > 100 else obj.response
    get_response_preview.short_description = 'Response Preview'

@admin.register(FavoriteQuery)
class FavoriteQueryAdmin(admin.ModelAdmin):
    list_display = ('user', 'query_preview', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('query', 'user__username')
    readonly_fields = ('created_at',)
    list_per_page = 25
    
    def query_preview(self, obj):
        return obj.query[:75] + '...' if len(obj.query) > 75 else obj.query
    query_preview.short_description = 'Query'

@admin.register(RecentSearch)
class RecentSearchAdmin(admin.ModelAdmin):
    list_display = ('user', 'query_preview', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('query', 'user__username')
    readonly_fields = ('created_at',)
    list_per_page = 25
    
    def query_preview(self, obj):
        return obj.query[:75] + '...' if len(obj.query) > 75 else obj.query
    query_preview.short_description = 'Query'

# Extend UserAdmin to show favorite queries and recent searches
class FavoriteQueryInline(admin.TabularInline):
    model = FavoriteQuery
    extra = 0
    fields = ('query', 'created_at')
    readonly_fields = ('created_at',)

class RecentSearchInline(admin.TabularInline):
    model = RecentSearch
    extra = 0
    fields = ('query', 'created_at')
    readonly_fields = ('created_at',)

# Unregister the default UserAdmin and register our custom one
admin.site.unregister(User)
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    inlines = [FavoriteQueryInline, RecentSearchInline]
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')

# Customize the admin site header and title
admin.site.site_header = "RAG Document Assistant Administration"
admin.site.site_title = "RAG Admin Portal"
admin.site.index_title = "Welcome to RAG Document Assistant Admin Portal"
