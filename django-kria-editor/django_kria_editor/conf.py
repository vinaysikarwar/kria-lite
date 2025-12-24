"""
Configuration settings for Django Kria Editor.
"""

from django.conf import settings

# Default configuration
DEFAULT_CONFIG = {
    'VERSION': 'advanced',  # 'basic', 'advanced', 'enterprise'
    'UPLOAD_PATH': 'kria-uploads/',
    'MAX_FILE_SIZE': 5 * 1024 * 1024,  # 5MB
    'ALLOWED_EXTENSIONS': ['jpg', 'jpeg', 'png', 'gif', 'webp'],
    'ENABLE_THUMBNAILS': True,
    'THUMBNAIL_SIZES': [(150, 150), (300, 300)],
    'USE_CLOUD_STORAGE': False,
    'STORAGE_BACKEND': 'default',
    'SANITIZE_HTML': True,
    'TOOLBAR_CONFIG': 'default',  # 'minimal', 'default', 'full'
    'HEIGHT': 400,
    'THEME': 'default',
    'ENABLE_AUTOSAVE': True,
    'AUTOSAVE_INTERVAL': 30,
    'ALLOWED_TAGS': [
        'p', 'br', 'strong', 'em', 'u', 's', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
        'ul', 'ol', 'li', 'a', 'img', 'blockquote', 'code', 'pre', 'table',
        'thead', 'tbody', 'tr', 'th', 'td', 'hr', 'div', 'span'
    ],
    'ALLOWED_ATTRIBUTES': {
        'a': ['href', 'title', 'target'],
        'img': ['src', 'alt', 'width', 'height', 'style'],
        'table': ['border', 'cellpadding', 'cellspacing', 'style'],
        'th': ['scope', 'style'],
        'td': ['colspan', 'rowspan', 'style'],
        'div': ['style', 'class'],
        'span': ['style', 'class'],
        'p': ['style', 'class'],
        'h1': ['style', 'class'],
        'h2': ['style', 'class'],
        'h3': ['style', 'class'],
        'h4': ['style', 'class'],
        'h5': ['style', 'class'],
        'h6': ['style', 'class'],
    },
    'IMAGE_QUALITY': 85,
    'ENABLE_COLLABORATION': False,
    'ENABLE_COMMENTS': False,
    'ENABLE_TRACK_CHANGES': False,
    'ENABLE_VERSION_HISTORY': False,
}

# Toolbar configurations
TOOLBAR_CONFIGS = {
    'minimal': [
        'bold', 'italic', '|',
        'link', 'image'
    ],
    'default': [
        'bold', 'italic', 'underline', '|',
        'h1', 'h2', 'h3', '|',
        'bulletedList', 'numberedList', '|',
        'link', 'image', 'table', '|',
        'toggleSource', 'fullscreen'
    ],
    'full': [
        'bold', 'italic', 'underline', 'strikethrough', '|',
        'h1', 'h2', 'h3', 'paragraph', '|',
        'alignLeft', 'alignCenter', 'alignRight', '|',
        'bulletedList', 'numberedList', 'outdent', 'indent', '|',
        'link', 'image', 'table', 'horizontalRule', '|',
        'codeBlock', 'quote', 'toggleSource', 'fullscreen'
    ]
}


def get_config():
    """
    Get the merged configuration from Django settings and defaults.
    """
    user_config = getattr(settings, 'KRIA_EDITOR', {})
    config = DEFAULT_CONFIG.copy()
    config.update(user_config)
    return config


def get_toolbar_config(toolbar_name):
    """
    Get toolbar configuration by name.
    """
    return TOOLBAR_CONFIGS.get(toolbar_name, TOOLBAR_CONFIGS['default'])


def get_js_file():
    """
    Get the appropriate JavaScript file based on the version.
    """
    config = get_config()
    version = config.get('VERSION', 'advanced')
    
    files = {
        'basic': 'django_kria_editor/js/editor.widget.min.js',
        'advanced': 'django_kria_editor/js/kria.editor.widget.min.js',
        'enterprise': 'django_kria_editor/js/kria.editor.v2.min.js',  # Using v2 for enterprise demo
    }
    
    return files.get(version, files['advanced'])