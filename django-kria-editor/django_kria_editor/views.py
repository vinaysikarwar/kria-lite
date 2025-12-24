"""
Django views for Kria Editor.
"""

import json
import logging
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.views.generic import View

from .utils import handle_upload

logger = logging.getLogger(__name__)


@csrf_exempt
@require_http_methods(["POST"])
def upload_image(request):
    """
    Handle image upload for the editor.
    """
    try:
        result = handle_upload(request)
        return JsonResponse(result)
    except ValueError as e:
        return JsonResponse({'error': str(e)}, status=400)
    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        return JsonResponse({'error': 'Upload failed'}, status=500)


@method_decorator(csrf_exempt, name='dispatch')
class UploadView(View):
    """
    Class-based view for handling image uploads.
    """
    
    def post(self, request, *args, **kwargs):
        """Handle POST requests for image upload."""
        try:
            result = handle_upload(request)
            return JsonResponse(result)
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)
        except Exception as e:
            logger.error(f"Upload error: {str(e)}")
            return JsonResponse({'error': 'Upload failed'}, status=500)
    
    def get(self, request, *args, **kwargs):
        """Handle GET requests - return upload form or info."""
        return JsonResponse({
            'message': 'POST your image file to this endpoint',
            'field_name': 'image',
            'max_size': '5MB',
            'allowed_formats': ['jpg', 'jpeg', 'png', 'gif', 'webp']
        })


@method_decorator(staff_member_required, name='dispatch')
class AdminUploadView(UploadView):
    """
    Admin-only upload view for enhanced security.
    """
    pass


@csrf_exempt
@require_http_methods(["POST"])
def sanitize_content(request):
    """
    Sanitize HTML content via AJAX.
    """
    try:
        data = json.loads(request.body)
        content = data.get('content', '')
        
        from .utils import sanitize_html
        sanitized = sanitize_html(content)
        
        return JsonResponse({
            'sanitized_content': sanitized,
            'original_length': len(content),
            'sanitized_length': len(sanitized),
        })
    except Exception as e:
        logger.error(f"Sanitization error: {str(e)}")
        return JsonResponse({'error': 'Sanitization failed'}, status=500)


@require_http_methods(["GET"])
def editor_config(request):
    """
    Return editor configuration as JSON.
    """
    from .conf import get_config, get_toolbar_config
    
    config = get_config()
    toolbar_name = config.get('TOOLBAR_CONFIG', 'default')
    toolbar = get_toolbar_config(toolbar_name)
    
    return JsonResponse({
        'version': config.get('VERSION', 'advanced'),
        'toolbar': toolbar,
        'height': config.get('HEIGHT', 400),
        'theme': config.get('THEME', 'default'),
        'upload_url': '/kria-editor/upload/',
        'sanitize': config.get('SANITIZE_HTML', True),
        'autosave': config.get('ENABLE_AUTOSAVE', True),
        'autosave_interval': config.get('AUTOSAVE_INTERVAL', 30),
    })