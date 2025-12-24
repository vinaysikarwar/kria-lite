"""
Django form widgets for Kria Editor.
"""

import json
from django import forms
from django.forms.renderers import get_default_renderer
from django.forms.utils import flatatt
from django.utils.html import format_html
from django.utils.safestring import mark_safe

from .conf import get_config, get_toolbar_config, get_js_file


class KriaEditorWidget(forms.Textarea):
    """
    A widget that renders the Kria Editor WYSIWYG interface.
    """
    
    template_name = 'django_kria_editor/widget.html'
    
    class Media:
        js = []  # Will be populated dynamically
        css = {
            'all': ('django_kria_editor/css/kria-editor.css',)
        }
    
    def __init__(self, config=None, attrs=None):
        self.config = config or {}
        super().__init__(attrs)
        
        # Set up media files
        self.media = forms.Media(
            js=[get_js_file()],
            css={'all': ('django_kria_editor/css/kria-editor.css',)}
        )
    
    def format_value(self, value):
        """
        Format the value for display in the widget.
        """
        if value is None:
            return ''
        if isinstance(value, dict):
            # Handle JSON field values
            return value.get('content', '')
        return str(value)
    
    def render(self, name, value, attrs=None, renderer=None):
        """
        Render the widget as HTML.
        """
        if renderer is None:
            renderer = get_default_renderer()
        
        # Merge widget config with global config
        global_config = get_config()
        widget_config = global_config.copy()
        widget_config.update(self.config)
        
        # Handle toolbar configuration
        toolbar_config = widget_config.get('toolbar', widget_config.get('TOOLBAR_CONFIG', 'default'))
        if isinstance(toolbar_config, str):
            toolbar_config = get_toolbar_config(toolbar_config)
        
        # Prepare final configuration for JavaScript
        js_config = {
            'height': widget_config.get('HEIGHT', 400),
            'toolbar': toolbar_config,
            'uploadUrl': widget_config.get('uploadUrl', '/kria-editor/upload/'),
            'uploadFieldName': widget_config.get('uploadFieldName', 'image'),
            'sanitize': widget_config.get('SANITIZE_HTML', True),
            'autosave': widget_config.get('ENABLE_AUTOSAVE', True),
            'autosaveInterval': widget_config.get('AUTOSAVE_INTERVAL', 30),
            'theme': widget_config.get('THEME', 'default'),
            'placeholder': widget_config.get('placeholder', ''),
        }
        
        # Add any custom config options
        for key, value in widget_config.items():
            if key not in js_config and not key.isupper():
                js_config[key] = value
        
        context = {
            'widget': {
                'name': name,
                'value': self.format_value(value),
                'attrs': attrs or {},
                'config': js_config,
                'config_json': json.dumps(js_config),
            }
        }
        
        return renderer.render(
            self.template_name,
            context,
            request=getattr(renderer, 'request', None)
        )
    
    def get_context(self, name, value, attrs):
        """
        Get the context for rendering the widget template.
        """
        # Merge widget config with global config
        global_config = get_config()
        widget_config = global_config.copy()
        widget_config.update(self.config)
        
        # Handle toolbar configuration
        toolbar_config = widget_config.get('toolbar', widget_config.get('TOOLBAR_CONFIG', 'default'))
        if isinstance(toolbar_config, str):
            toolbar_config = get_toolbar_config(toolbar_config)
        
        # Prepare final configuration for JavaScript
        js_config = {
            'height': widget_config.get('HEIGHT', 400),
            'toolbar': toolbar_config,
            'uploadUrl': widget_config.get('uploadUrl', '/kria-editor/upload/'),
            'uploadFieldName': widget_config.get('uploadFieldName', 'image'),
            'sanitize': widget_config.get('SANITIZE_HTML', True),
            'autosave': widget_config.get('ENABLE_AUTOSAVE', True),
            'autosaveInterval': widget_config.get('AUTOSAVE_INTERVAL', 30),
            'theme': widget_config.get('THEME', 'default'),
            'placeholder': widget_config.get('placeholder', ''),
        }
        
        # Add any custom config options
        for key, value in widget_config.items():
            if key not in js_config and not key.isupper():
                js_config[key] = value
        
        context = super().get_context(name, value, attrs)
        context['widget']['config'] = js_config
        context['widget']['config_json'] = json.dumps(js_config)
        
        return context


class KriaEditorAdminWidget(KriaEditorWidget):
    """
    A specialized widget for Django admin interface.
    """
    
    class Media:
        js = []  # Will be populated dynamically
        css = {
            'all': (
                'django_kria_editor/css/kria-editor.css',
                'django_kria_editor/css/admin.css',
            )
        }
    
    def __init__(self, config=None, attrs=None):
        # Default admin-specific configuration
        admin_config = {
            'height': 300,
            'toolbar': 'default',
            'theme': 'admin',
        }
        
        if config:
            admin_config.update(config)
        
        super().__init__(config=admin_config, attrs=attrs)
        
        # Set up media files for admin
        self.media = forms.Media(
            js=[get_js_file()],
            css={
                'all': (
                    'django_kria_editor/css/kria-editor.css',
                    'django_kria_editor/css/admin.css',
                )
            }
        )