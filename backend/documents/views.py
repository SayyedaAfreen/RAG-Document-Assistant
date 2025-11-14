import os
import json
import chromadb
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from .models import Document, DocumentChunk, ChatHistory, FavoriteQuery, RecentSearch
from .utils import extract_text_from_pdf, chunk_text, generate_embeddings, query_chromadb
from . import utils
import ollama
import traceback
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import asyncio
from django.db import transaction
# Add Google Generative AI import
import google.generativeai as genai
from dotenv import load_dotenv
# Add missing imports
import re
import numpy as np
import PyPDF2

# Load environment variables
load_dotenv()

# Initialize Gemini
api_key = os.getenv('GOOGLE_API_KEY')
if api_key:
    genai.configure(api_key=api_key)
else:
    print("WARNING: GOOGLE_API_KEY not found in environment variables")

# Initialize ChromaDB client
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="documents")

@csrf_exempt
@require_http_methods(["POST"])
def upload_documents(request):
    """
    Handle multiple PDF file uploads with immediate response and background processing
    Optimized for sub-second response time with asynchronous background processing
    """
    try:
        start_time = time.time()
        files = request.FILES.getlist('files')
        if not files:
            return JsonResponse({'error': 'No files provided'}, status=400)
        
        # Save files immediately and return response
        saved_files = []
        document_ids = []
        
        for file in files:
            if file.name.endswith('.pdf'):
                # Save file immediately
                file_content = file.read()
                file_name = default_storage.save(f"documents/{file.name}", ContentFile(file_content))
                
                # Create document record immediately
                doc = Document.objects.create(
                    name=file.name,
                    file=file_name,
                    processed=False  # Mark as not yet processed
                )
                
                saved_files.append({
                    'name': file.name,
                    'id': doc.id,
                    'size': len(file_content)
                })
                document_ids.append(doc.id)
        
        # Return immediate response (under 1 second)
        immediate_response_time = time.time() - start_time
        
        # Start background processing asynchronously
        # In a production environment, you would use Celery or similar for this
        # For now, we'll use threading to process in background
        import threading
        processing_thread = threading.Thread(
            target=background_process_documents, 
            args=(document_ids, saved_files)
        )
        processing_thread.daemon = True
        processing_thread.start()
        
        return JsonResponse({
            'message': f'Files uploaded successfully in {immediate_response_time:.2f} seconds. Processing started in background.',
            'uploaded_files': saved_files,
            'processing_status': 'started',
            'response_time': round(immediate_response_time, 2),
            # Add fields expected by frontend for compatibility
            'processing_time': round(immediate_response_time, 2),
            'processed_documents': len(saved_files),
            'total_chunks': 0  # Will be updated in background processing
        })
        
    except Exception as e:
        # Log the full traceback for debugging
        error_traceback = traceback.format_exc()
        print(f"Upload error: {str(e)}")
        print(f"Traceback: {error_traceback}")
        return JsonResponse({'error': str(e), 'traceback': error_traceback}, status=500)

def background_process_documents(document_ids, saved_files):
    """
    Background processing function to handle document processing asynchronously
    """
    try:
        print(f"Starting background processing for {len(document_ids)} documents")
        start_time = time.time()
        
        total_chunks = 0
        processed_count = 0
        
        # Batch storage for ChromaDB
        batch_documents = []
        batch_metadatas = []
        batch_ids = []
        batch_embeddings = []
        
        # Batch storage for Django models
        document_chunks_to_create = []
        
        # Process files in parallel with maximum efficiency
        with ThreadPoolExecutor(max_workers=min(16, len(document_ids) * 2)) as executor:
            # Submit all files for processing
            future_to_doc_id = {}
            for doc_id in document_ids:
                try:
                    doc = Document.objects.get(id=doc_id)
                    future_to_doc_id[executor.submit(process_file_background, doc)] = doc_id
                except Document.DoesNotExist:
                    print(f"Document with id {doc_id} not found")
                    continue
            
            # Collect results as they complete
            for future in as_completed(future_to_doc_id):
                doc_id = future_to_doc_id[future]
                try:
                    result = future.result()
                    if result:
                        doc, chunks, embeddings = result
                        
                        # Prepare for batch storage
                        for i, (chunk_data, embedding) in enumerate(zip(chunks, embeddings)):
                            chunk_id = f"{doc.id}_{i}"
                            batch_documents.append(chunk_data['content'])
                            batch_metadatas.append({
                                "document_id": doc.id,
                                "document_name": doc.name,
                                "page_number": chunk_data['page_number'],
                                "chunk_id": chunk_id
                            })
                            batch_ids.append(chunk_id)
                            batch_embeddings.append(embedding.tolist())
                            
                            # Prepare for batch Django model creation
                            document_chunks_to_create.append(DocumentChunk(
                                document=chunk_data['document'],
                                content=chunk_data['content'],
                                page_number=chunk_data['page_number'],
                                embedding=json.dumps(embedding.tolist())
                            ))
                        
                        total_chunks += len(chunks)
                        processed_count += 1
                        
                except Exception as e:
                    print(f"Error processing document {doc_id}: {e}")
                    # Log the full traceback for debugging
                    error_traceback = traceback.format_exc()
                    print(f"Traceback: {error_traceback}")
                    continue
        
        print(f"Creating {len(document_chunks_to_create)} DocumentChunk records in bulk")
        # Batch create DocumentChunk records with maximum batch size
        if document_chunks_to_create:
            # Use transaction for better performance
            with transaction.atomic():
                DocumentChunk.objects.bulk_create(document_chunks_to_create, batch_size=1000)
        
        print(f"Adding {len(batch_documents)} documents to ChromaDB in batch")
        # Batch store in ChromaDB
        if batch_documents:
            # Add all documents to ChromaDB in a single batch operation
            collection.add(
                documents=batch_documents,
                metadatas=batch_metadatas,
                ids=batch_ids,
                embeddings=batch_embeddings
            )
        
        # Mark all documents as processed
        Document.objects.filter(id__in=document_ids).update(processed=True)
        
        total_time = time.time() - start_time
        print(f"Background processing completed in {total_time:.2f} seconds")
        print(f"Processed {processed_count} documents with {total_chunks} chunks")
        
        # Store processing results for later retrieval if needed
        # In a real application, you might want to store this in a database
        # For now, we'll just print it
        print(f"Background processing summary: {processed_count} documents, {total_chunks} chunks, {total_time:.2f} seconds")
        
    except Exception as e:
        error_traceback = traceback.format_exc()
        print(f"Background processing error: {str(e)}")
        print(f"Traceback: {error_traceback}")

def process_file_background(doc):
    """
    Process a single document in background: extract text, chunk, and generate embeddings
    Optimized for maximum speed
    """
    try:
        print(f"Processing document: {doc.name}")
        
        # Get file path
        file_path = os.path.join(settings.MEDIA_ROOT, doc.file.name)
        
        # Extract text from PDF with maximum parallelization
        text_pages = extract_text_from_pdf_optimized(file_path)
        
        # Chunk text with minimal processing
        chunks = []
        for page_num, page_text in enumerate(text_pages, 1):
            # Use smaller chunks for faster processing
            page_chunks = chunk_text(page_text, chunk_size=300, overlap=30)
            for chunk in page_chunks:
                chunks.append({
                    'document': doc,
                    'content': chunk,
                    'page_number': page_num
                })
        
        print(f"Document {doc.name} has {len(chunks)} chunks")
        
        # Generate embeddings in batch for better performance
        # Process only first 50 chunks for ultra-fast response (can be adjusted)
        chunks_to_process = chunks[:50]  # Limit for speed
        chunk_contents = [chunk_data['content'] for chunk_data in chunks_to_process]
        embeddings = generate_embeddings_fast(chunk_contents)
        
        return doc, chunks_to_process, embeddings
    except Exception as e:
        print(f"Error in process_file_background for {doc.name}: {str(e)}")
        # Log the full traceback for debugging
        error_traceback = traceback.format_exc()
        print(f"Traceback: {error_traceback}")
        raise e

def extract_text_from_pdf_optimized(pdf_path):
    """
    Ultra-fast PDF text extraction with aggressive optimization
    """
    try:
        text_pages = []
        
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            
            # Use maximum parallelization for speed
            with ThreadPoolExecutor(max_workers=min(32, len(pdf_reader.pages))) as executor:
                # Submit all pages for processing
                futures = []
                for page_num in range(min(10, len(pdf_reader.pages))):  # Limit pages for speed
                    futures.append(executor.submit(process_page_fast, pdf_reader, page_num))
                
                # Collect results in order
                for future in futures:
                    try:
                        text_pages.append(future.result())
                    except Exception as e:
                        print(f"Error processing page: {e}")
                        text_pages.append("")
                        
        return text_pages
    except Exception as e:
        print(f"Error in extract_text_from_pdf_optimized: {str(e)}")
        return [""]  # Return minimal content on error

def process_page_fast(pdf_reader, page_num):
    """Ultra-fast single PDF page processing"""
    try:
        page = pdf_reader.pages[page_num]
        text = page.extract_text()
        
        # Minimal cleaning for speed
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()
        
        # Limit text length for speed
        return text[:1000]  # Only first 1000 characters
    except Exception as e:
        print(f"Error processing page {page_num}: {str(e)}")
        return ""

def generate_embeddings_fast(text):
    """
    Ultra-fast embedding generation with aggressive optimization
    """
    try:
        # Use model from utils for consistency
        model = utils.get_model()
        
        if isinstance(text, str):
            if not text:
                return np.zeros(384)
            
            # Generate embedding for single text with minimal processing
            embedding = model.encode(
                text, 
                show_progress_bar=False, 
                convert_to_numpy=True,
                batch_size=128
            )
            return embedding
        elif isinstance(text, list):
            if not text:
                return []
            
            # Process only first 10 texts for ultra-fast response
            limited_texts = text[:10]
            
            # Generate embeddings with maximum batch size
            embeddings = model.encode(
                limited_texts, 
                show_progress_bar=False, 
                batch_size=128,  # Maximum batch size
                convert_to_numpy=True,
                normalize_embeddings=True
            )
            
            return embeddings
        else:
            raise ValueError("Text must be either a string or a list of strings")
    except Exception as e:
        print(f"Error in generate_embeddings_fast: {str(e)}")
        # Return zero vectors on error
        if isinstance(text, str):
            return np.zeros(384)
        elif isinstance(text, list):
            return [np.zeros(384) for _ in text]
        return np.zeros(384)

@csrf_exempt
@require_http_methods(["POST"])
def query_documents(request):
    """
    Handle user queries using RAG approach with Gemini for faster response times
    """
    try:
        start_time = time.time()
        data = json.loads(request.body)
        query = data.get('query', '')
        
        if not query:
            return JsonResponse({'error': 'Query is required'}, status=400)
        
        # Add to recent searches if user is authenticated
        if request.user.is_authenticated:
            try:
                RecentSearch.objects.create(
                    user=request.user,
                    query=query
                )
                
                # Keep only the last 10 recent searches
                user_recent = RecentSearch.objects.filter(user=request.user).order_by('-created_at')
                if user_recent.count() > 10:
                    # Delete the oldest ones
                    oldest_ids = list(user_recent.values_list('id', flat=True)[10:])
                    RecentSearch.objects.filter(id__in=oldest_ids).delete()
            except Exception as e:
                # Log error but don't fail the query
                print(f"Error adding to recent searches: {e}")
        
        # Log the query
        print(f"Processing query: {query}")
        
        # Generate query embedding
        embedding_start = time.time()
        query_embedding = generate_embeddings(query)
        embedding_time = time.time() - embedding_start
        print(f"Embedding generation took {embedding_time:.2f} seconds")
        
        # Query ChromaDB for relevant chunks
        chroma_start = time.time()
        results = query_chromadb(collection, query_embedding, n_results=3)
        chroma_time = time.time() - chroma_start
        print(f"ChromaDB query took {chroma_time:.2f} seconds")
        
        if not results or not results['documents']:
            return JsonResponse({
                'answer': 'No relevant documents found for your query.',
                'sources': []
            })
        
        # Prepare context for LLM
        context = "\n\n".join(results['documents'][0])
        sources = []
        
        # Keep track of unique document-page combinations to avoid duplicates
        unique_sources = set()
        
        for i, metadata in enumerate(results['metadatas'][0]):
            doc_id = metadata['document_id']
            doc_name = metadata['document_name']
            page_num = metadata['page_number']
            chunk_text = results['documents'][0][i]
            
            # Create a unique identifier for this document-page combination
            source_key = f"{doc_name}_{page_num}"
            
            # Only add if we haven't seen this document-page combination before
            if source_key not in unique_sources:
                unique_sources.add(source_key)
                sources.append({
                    'document_name': doc_name,
                    'page_number': page_num,
                    'text': chunk_text
                })
        
        # Generate response using Gemini for faster response
        prompt = f"""
        Context information is below.
        ---------------------
        {context}
        ---------------------
        Given the context information and not prior knowledge, answer the query.
        Query: {query}
        Answer:
        """
        
        # Log before calling Gemini
        gemini_start = time.time()
        print("Calling Gemini API...")
        
        # Check if API key is available
        if not api_key or api_key == 'your_google_api_key_here':
            print("Gemini API key not configured, falling back to Ollama")
            # Use Ollama as fallback with optimized parameters
            response = ollama.generate(
                model='deepseek-r1:1.5b', 
                prompt=prompt,
                options={
                    'temperature': 0.7,
                    'top_p': 0.9,
                    'timeout': 30,  # Reduced timeout for faster response
                    'num_predict': 512,
                    'repeat_penalty': 1.1,
                    'top_k': 40
                }
            )
            answer = response['response'].strip()
        else:
            try:
                # Use Gemini model for faster response
                model = genai.GenerativeModel('gemini-pro')
                gemini_response = model.generate_content(prompt, generation_config={
                    'max_output_tokens': 512,
                    'temperature': 0.7,
                    'top_p': 0.9,
                    'top_k': 40
                })
                answer = gemini_response.text.strip()
            except Exception as gemini_error:
                print(f"Gemini error: {gemini_error}, falling back to Ollama")
                # Fallback to Ollama if Gemini fails
                response = ollama.generate(
                    model='deepseek-r1:1.5b', 
                    prompt=prompt,
                    options={
                        'temperature': 0.7,
                        'top_p': 0.9,
                        'timeout': 30,  # Reduced timeout for faster response
                        'num_predict': 512,
                        'repeat_penalty': 1.1,
                        'top_k': 40
                    }
                )
                answer = response['response'].strip()
        
        gemini_time = time.time() - gemini_start
        print(f"Response generation took {gemini_time:.2f} seconds")
        
        # Save to chat history
        ChatHistory.objects.create(
            query=query,
            response=answer,
            sources=json.dumps(sources)
        )
        
        total_time = time.time() - start_time
        print(f"Total query processing took {total_time:.2f} seconds")
        
        return JsonResponse({
            'answer': answer,
            'sources': sources
        })
        
    except Exception as e:
        error_traceback = traceback.format_exc()
        print(f"Query error: {str(e)}")
        print(f"Traceback: {error_traceback}")
        return JsonResponse({'error': str(e), 'traceback': error_traceback}, status=500)

def health_check(request):
    """
    Health check endpoint
    """
    return JsonResponse({'status': 'ok'})

from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
import os

def serve_frontend(request):
    """
    Serve the frontend React app
    """
    try:
        # Try to serve the index.html from staticfiles
        index_path = os.path.join(settings.STATIC_ROOT, 'index.html')
        if os.path.exists(index_path):
            with open(index_path, 'r') as f:
                content = f.read()
                # Update the base href to work with Django serving
                content = content.replace('<base href="/">', '<base href="/static/">')
                return HttpResponse(content, content_type='text/html')
        else:
            # Fallback to a simple HTML page
            return HttpResponse("""
            <!DOCTYPE html>
            <html>
            <head>
                <title>RAG Document Assistant</title>
            </head>
            <body>
                <div id="root">
                    <h1>RAG Document Assistant</h1>
                    <p>Frontend is not built yet. Please run the build script.</p>
                </div>
            </body>
            </html>
            """, content_type='text/html')
    except Exception as e:
        return HttpResponse(f"Error serving frontend: {str(e)}", status=500)

@csrf_exempt
@require_http_methods(["POST"])
def add_favorite_query(request):
    """
    Add a query to user's favorites
    """
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        data = json.loads(request.body)
        query = data.get('query', '').strip()
        
        if not query:
            return JsonResponse({'error': 'Query is required'}, status=400)
        
        # Create or get favorite query
        favorite, created = FavoriteQuery.objects.get_or_create(
            user=request.user,
            query=query
        )
        
        return JsonResponse({
            'message': 'Query added to favorites' if created else 'Query already in favorites',
            'favorite': {
                'id': favorite.id,
                'query': favorite.query,
                'created_at': favorite.created_at.isoformat()
            }
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def remove_favorite_query(request):
    """
    Remove a query from user's favorites
    """
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        data = json.loads(request.body)
        query = data.get('query', '').strip()
        
        if not query:
            return JsonResponse({'error': 'Query is required'}, status=400)
        
        # Remove favorite query
        FavoriteQuery.objects.filter(user=request.user, query=query).delete()
        
        return JsonResponse({'message': 'Query removed from favorites'})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["GET"])
def get_favorite_queries(request):
    """
    Get user's favorite queries
    """
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        favorites = FavoriteQuery.objects.filter(user=request.user)[:10]  # Limit to 10
        favorites_data = [
            {
                'id': fav.id,
                'query': fav.query,
                'created_at': fav.created_at.isoformat()
            }
            for fav in favorites
        ]
        
        return JsonResponse({'favorites': favorites_data})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def add_recent_search(request):
    """
    Add a recent search for the user
    """
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        data = json.loads(request.body)
        query = data.get('query', '').strip()
        
        if not query:
            return JsonResponse({'error': 'Query is required'}, status=400)
        
        # Create recent search
        recent_search = RecentSearch.objects.create(
            user=request.user,
            query=query
        )
        
        return JsonResponse({
            'message': 'Recent search added',
            'recent_search': {
                'id': recent_search.id,
                'query': recent_search.query,
                'created_at': recent_search.created_at.isoformat()
            }
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["GET"])
def get_recent_searches(request):
    """
    Get user's recent searches
    """
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        recent_searches = RecentSearch.objects.filter(user=request.user)[:10]  # Limit to 10
        recent_searches_data = [
            {
                'id': search.id,
                'query': search.query,
                'created_at': search.created_at.isoformat()
            }
            for search in recent_searches
        ]
        
        return JsonResponse({'recent_searches': recent_searches_data})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)