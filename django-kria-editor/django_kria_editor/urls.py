"""
URL configuration for Django Kria Editor.
"""

from django.urls import path
from . import views

app_name = 'django_kria_editor'

urlpatterns = [
    # Image upload endpoint
    path('upload/', views.upload_image, name='upload'),
    
    # Alternative class-based upload view
    path('upload-view/', views.UploadView.as_view(), name='upload_view'),
    
    # Admin-only upload (requires staff privileges)
    path('admin-upload/', views.AdminUploadView.as_view(), name='admin_upload'),
    
    # Content sanitization endpoint
    path('sanitize/', views.sanitize_content, name='sanitize'),
    
    # Editor configuration endpoint
    path('config/', views.editor_config, name='config'),
]