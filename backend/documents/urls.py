from django.urls import path
from . import views
from . import auth_views

urlpatterns = [
    path('documents/upload', views.upload_documents, name='upload_documents'),
    path('query', views.query_documents, name='query_documents'),
    path('health', views.health_check, name='health_check'),
    # Authentication endpoints
    path('auth/signup', auth_views.signup, name='signup'),
    path('auth/login', auth_views.login_view, name='login'),
    path('auth/logout', auth_views.logout_view, name='logout'),
    path('auth/status', auth_views.user_status, name='user_status'),
    # Favorite and recent search endpoints
    path('favorites/add', views.add_favorite_query, name='add_favorite'),
    path('favorites/remove', views.remove_favorite_query, name='remove_favorite'),
    path('favorites', views.get_favorite_queries, name='get_favorites'),
    path('recent/add', views.add_recent_search, name='add_recent'),
    path('recent', views.get_recent_searches, name='get_recent'),
    # Serve frontend
    path('', views.serve_frontend, name='serve_frontend'),
]