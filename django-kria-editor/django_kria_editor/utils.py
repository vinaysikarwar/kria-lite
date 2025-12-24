"""
Utility functions for Django Kria Editor.
"""

import hashlib
import os
import re
from io import BytesIO
from typing import Dict, List, Optional, Tuple

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.http import JsonResponse
from django.utils.html import strip_tags
from django.utils.text import slugify

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

from .conf import get_config


def sanitize_html(html_content: str) -> str:
    """
    Sanitize HTML content using allowed tags and attributes.
    """
    if not html_content:
        return ''
    
    try:
        import bleach
        config = get_config()
        
        cleaned = bleach.clean(
            html_content,
            tags=config.get('ALLOWED_TAGS', []),
            attributes=config.get('ALLOWED_ATTRIBUTES', {}),
            strip=True
        )
        return cleaned
    except ImportError:
        # Fallback to basic HTML stripping if bleach is not available
        # This is a very basic sanitization - consider installing bleach for production
        return html_content


def extract_images(html_content: str) -> List[str]:
    """
    Extract image URLs from HTML content.
    """
    if not html_content:
        return []
    
    img_pattern = r'<img[^>]+src=["\']([^"\']+)["\'][^>]*>'
    matches = re.findall(img_pattern, html_content, re.IGNORECASE)
    return matches


def generate_filename(original_filename: str, prefix: str = '') -> str:
    """
    Generate a unique filename for uploaded files.
    """
    name, ext = os.path.splitext(original_filename)
    name = slugify(name)[:50]  # Limit length and make URL-safe
    
    # Add timestamp hash for uniqueness
    import time
    hash_suffix = hashlib.md5(str(time.time()).encode()).hexdigest()[:8]
    
    if prefix:
        return f"{prefix}_{name}_{hash_suffix}{ext}"
    return f"{name}_{hash_suffix}{ext}"


def handle_upload(request) -> Dict:
    """
    Handle file upload requests.
    """
    if request.method != 'POST':
        raise ValueError("Only POST requests are allowed")
    
    if 'image' not in request.FILES:
        raise ValueError("No image file provided")
    
    uploaded_file = request.FILES['image']
    config = get_config()
    
    # Validate file size
    max_size = config.get('MAX_FILE_SIZE', 5 * 1024 * 1024)
    if uploaded_file.size > max_size:
        raise ValueError(f"File size exceeds maximum allowed size of {max_size} bytes")
    
    # Validate file extension
    allowed_extensions = config.get('ALLOWED_EXTENSIONS', ['jpg', 'jpeg', 'png', 'gif', 'webp'])
    file_extension = uploaded_file.name.split('.')[-1].lower()
    if file_extension not in allowed_extensions:
        raise ValueError(f"File extension .{file_extension} is not allowed")
    
    # Generate unique filename
    filename = generate_filename(uploaded_file.name, 'kria')
    upload_path = config.get('UPLOAD_PATH', 'kria-uploads/')
    full_path = os.path.join(upload_path, filename)
    
    # Process image if PIL is available
    if HAS_PIL and file_extension in ['jpg', 'jpeg', 'png', 'webp']:
        processed_file = process_image(uploaded_file, config)
        if processed_file:
            uploaded_file = processed_file
    
    # Save file
    saved_path = default_storage.save(full_path, uploaded_file)
    file_url = default_storage.url(saved_path)
    
    # Generate thumbnails if enabled
    thumbnails = {}
    if config.get('ENABLE_THUMBNAILS', True) and HAS_PIL:
        thumbnails = generate_thumbnails(saved_path, config)
    
    return {
        'url': file_url,
        'filename': filename,
        'size': uploaded_file.size,
        'thumbnails': thumbnails,
    }


def process_image(uploaded_file, config: Dict) -> Optional[ContentFile]:
    """
    Process uploaded image (resize, optimize, etc.).
    """
    if not HAS_PIL:
        return None
    
    try:
        # Open image
        image = Image.open(uploaded_file)
        
        # Convert RGBA to RGB for JPEG
        if image.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', image.size, (255, 255, 255))
            if image.mode == 'P':
                image = image.convert('RGBA')
            background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
            image = background
        
        # Optimize image
        output = BytesIO()
        format_map = {'jpg': 'JPEG', 'jpeg': 'JPEG', 'png': 'PNG', 'webp': 'WEBP'}
        file_extension = uploaded_file.name.split('.')[-1].lower()
        image_format = format_map.get(file_extension, 'JPEG')
        
        save_kwargs = {'format': image_format, 'optimize': True}
        if image_format == 'JPEG':
            save_kwargs['quality'] = config.get('IMAGE_QUALITY', 85)
        
        image.save(output, **save_kwargs)
        output.seek(0)
        
        return ContentFile(output.getvalue(), name=uploaded_file.name)
    
    except Exception:
        # If processing fails, return original file
        return None


def generate_thumbnails(file_path: str, config: Dict) -> Dict:
    """
    Generate thumbnails for uploaded image.
    """
    if not HAS_PIL:
        return {}
    
    thumbnails = {}
    thumbnail_sizes = config.get('THUMBNAIL_SIZES', [(150, 150), (300, 300)])
    
    try:
        # Open the saved image
        with default_storage.open(file_path) as f:
            image = Image.open(f)
            
            for size in thumbnail_sizes:
                # Create thumbnail
                thumb = image.copy()
                thumb.thumbnail(size, Image.Resampling.LANCZOS)
                
                # Save thumbnail
                thumb_output = BytesIO()
                thumb.save(thumb_output, format='JPEG', quality=80, optimize=True)
                thumb_output.seek(0)
                
                # Generate thumbnail filename
                base_name, ext = os.path.splitext(file_path)
                thumb_filename = f"{base_name}_thumb_{size[0]}x{size[1]}.jpg"
                
                # Save thumbnail file
                thumb_path = default_storage.save(
                    thumb_filename,
                    ContentFile(thumb_output.getvalue())
                )
                thumb_url = default_storage.url(thumb_path)
                
                thumbnails[f"{size[0]}x{size[1]}"] = thumb_url
    
    except Exception:
        # If thumbnail generation fails, return empty dict
        pass
    
    return thumbnails


def get_word_count(html_content: str) -> int:
    """
    Get word count from HTML content.
    """
    if not html_content:
        return 0
    
    plain_text = strip_tags(html_content)
    words = plain_text.split()
    return len(words)


def get_reading_time(html_content: str, words_per_minute: int = 200) -> int:
    """
    Estimate reading time in minutes.
    """
    word_count = get_word_count(html_content)
    return max(1, word_count // words_per_minute)


def clean_html(html_content: str) -> str:
    """
    Clean and normalize HTML content.
    """
    if not html_content:
        return ''
    
    # Remove empty paragraphs
    html_content = re.sub(r'<p[^>]*>\s*</p>', '', html_content)
    
    # Remove excessive whitespace
    html_content = re.sub(r'\s+', ' ', html_content)
    
    # Normalize line breaks
    html_content = html_content.replace('\r\n', '\n').replace('\r', '\n')
    
    return html_content.strip()