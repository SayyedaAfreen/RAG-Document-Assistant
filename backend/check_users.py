import os
import django
from django.conf import settings

# Add the project directory to the Python path
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rag_backend.settings')

# Setup Django
django.setup()

# Now we can import Django models
from django.contrib.auth.models import User

print("Users in database:")
users = User.objects.all()
if users:
    for user in users:
        print(f"- {user.username} ({user.email})")
else:
    print("No users found in the database.")
    # Create a test user
    try:
        user = User.objects.create_user('testuser', 'test@example.com', 'testpassword')
        print(f"Created test user: {user.username}")
    except Exception as e:
        print(f"Error creating test user: {e}")

print("\nSuperusers:")
superusers = User.objects.filter(is_superuser=True)
if superusers:
    for user in superusers:
        print(f"- {user.username} ({user.email})")
else:
    print("No superusers found.")
    # Create a superuser
    try:
        superuser = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print(f"Created superuser: {superuser.username}")
    except Exception as e:
        print(f"Error creating superuser: {e}")