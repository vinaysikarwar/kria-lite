"""
Template tags for Django Kria Editor.
"""

import json
from django import template
from django.forms import BoundField
from django.utils.safestring import mark_safe

from ..conf import get_config, get_js_file
from ..widgets import KriaEditorWidget

register = template.Library()


@register.inclusion_tag('django_kria_editor/media.html')
def kria_editor_media():
    """
    Include the necessary CSS and JavaScript files for Kria Editor.
    
    Usage:
        {% load kria_editor_tags %}
        {% kria_editor_media %}
    """
    config = get_config()
    js_file = get_js_file()
    
    return {
        'js_file': js_file,
        'config': config,
    }


@register.inclusion_tag('django_kria_editor/editor.html')
def kria_editor(field, config=None):
    """
    Render a form field with Kria Editor.
    
    Usage:
        {% load kria_editor_tags %}
        {% kria_editor form.content %}
        {% kria_editor form.content config='{"height": 300}' %}
    """
    widget_config = {}
    
    # Parse config if provided
    if config:
        if isinstance(config, str):
            try:
                widget_config = json.loads(config)
            except json.JSONDecodeError:
                pass
        elif isinstance(config, dict):
            widget_config = config
    
    # If field is a BoundField, render it with KriaEditorWidget
    if isinstance(field, BoundField):
        # Create a new widget with the config
        widget = KriaEditorWidget(config=widget_config)
        
        # Render the field with the new widget
        field.field.widget = widget
        rendered_field = field
    else:
        # If it's not a BoundField, assume it's a widget or form field
        rendered_field = field
    
    return {
        'field': rendered_field,
        'config': widget_config,
    }


@register.simple_tag
def kria_editor_init(selector, config=None):
    """
    Generate JavaScript code to initialize Kria Editor on existing elements.
    
    Usage:
        {% load kria_editor_tags %}
        {% kria_editor_init '#my-editor' %}
        {% kria_editor_init '.editor-class' config='{"height": 400}' %}
    """
    widget_config = get_config()
    
    # Parse and merge config if provided
    if config:
        if isinstance(config, str):
            try:
                custom_config = json.loads(config)
                widget_config.update(custom_config)
            except json.JSONDecodeError:
                pass
        elif isinstance(config, dict):
            widget_config.update(config)
    
    # Prepare JavaScript configuration
    js_config = {
        'height': widget_config.get('HEIGHT', 400),
        'toolbar': widget_config.get('TOOLBAR_CONFIG', 'default'),
        'uploadUrl': widget_config.get('uploadUrl', '/kria-editor/upload/'),
        'uploadFieldName': widget_config.get('uploadFieldName', 'image'),
        'sanitize': widget_config.get('SANITIZE_HTML', True),
        'autosave': widget_config.get('ENABLE_AUTOSAVE', True),
        'autosaveInterval': widget_config.get('AUTOSAVE_INTERVAL', 30),
        'theme': widget_config.get('THEME', 'default'),
    }
    
    # Add any custom config options
    for key, value in widget_config.items():
        if key not in js_config and not key.isupper():
            js_config[key] = value
    
    js_code = f"""
    <script>
    document.addEventListener('DOMContentLoaded', function() {{
        var elements = document.querySelectorAll('{selector}');
        window.kriaEditorInstances = window.kriaEditorInstances || [];
        
        elements.forEach(function(element) {{
            try {{
                var editor = WYSIWYG.init(element, {json.dumps(js_config)});
                window.kriaEditorInstances.push(editor);
            }} catch (error) {{
                console.error('Failed to initialize Kria Editor:', error);
            }}
        }});
    }});
    </script>
    """
    
    return mark_safe(js_code)


@register.filter
def kria_editor_word_count(value):
    """
    Get word count from HTML content.
    
    Usage:
        {{ content|kria_editor_word_count }}
    """
    from ..utils import get_word_count
    return get_word_count(value or '')


@register.filter
def kria_editor_reading_time(value, words_per_minute=200):
    """
    Get estimated reading time from HTML content.
    
    Usage:
        {{ content|kria_editor_reading_time }}
        {{ content|kria_editor_reading_time:250 }}
    """
    from ..utils import get_reading_time
    return get_reading_time(value or '', words_per_minute)


@register.filter
def kria_editor_extract_images(value):
    """
    Extract image URLs from HTML content.
    
    Usage:
        {{ content|kria_editor_extract_images }}
    """
    from ..utils import extract_images
    return extract_images(value or '')


@register.filter
def kria_editor_sanitize(value):
    """
    Sanitize HTML content.
    
    Usage:
        {{ content|kria_editor_sanitize }}
    """
    from ..utils import sanitize_html
    return mark_safe(sanitize_html(value or ''))


@register.simple_tag
def kria_editor_version():
    """
    Get the current editor version.
    
    Usage:
        {% kria_editor_version %}
    """
    config = get_config()
    return config.get('VERSION', 'advanced')


@register.simple_tag
def kria_editor_config_json():
    """
    Get the full editor configuration as JSON.
    
    Usage:
        {% kria_editor_config_json %}
    """
    config = get_config()
    return mark_safe(json.dumps(config))


@register.inclusion_tag('django_kria_editor/admin_media.html')
def kria_editor_admin_media():
    """
    Include media files for Django admin.
    
    Usage in admin templates:
        {% load kria_editor_tags %}
        {% kria_editor_admin_media %}
    """
    config = get_config()
    js_file = get_js_file()
    
    return {
        'js_file': js_file,
        'config': config,
        'admin_theme': True,
    }