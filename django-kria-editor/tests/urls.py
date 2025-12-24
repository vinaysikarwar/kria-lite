"""
Test URLs for Django Kria Editor.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('kria-editor/', include('django_kria_editor.urls')),
]