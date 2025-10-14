from django.urls import path
from . import views
from . import auth_views

urlpatterns = [
    path('documents/upload', views.upload_documents, name='upload_documents'),
    path('query', views.query_documents, name='query_documents'),
    path('chat-history', views.get_chat_history, name='get_chat_history'),
    path('health', views.health_check, name='health_check'),
    # Authentication endpoints
    path('auth/signup', auth_views.signup, name='signup'),
    path('auth/login', auth_views.login_view, name='login'),
    path('auth/logout', auth_views.logout_view, name='logout'),
    path('auth/status', auth_views.user_status, name='user_status'),
]