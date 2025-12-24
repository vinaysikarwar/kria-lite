"""
Django model fields for Kria Editor v2 (Enhanced Edition).
"""

from django.db import models
from django.core import exceptions
from django.utils.html import strip_tags
from django.utils.translation import gettext_lazy as _

from .widgets_v2 import KriaEditorV2Widget, KriaEditorV2AdminWidget
from .form_fields import KriaEditorFormField
from .utils import sanitize_html, count_words


class KriaEditorV2Field(models.TextField):
    """
    A model field for storing rich HTML content created with Kria Editor v2.
    
    Features:
    - Enhanced text formatting (highlight, subscript, superscript)
    - Advanced tables and media support
    - Interactive checklists and collapsible sections
    - Templates and snippets
    - Automatic HTML sanitization
    - Word count and content statistics
    """
    
    description = _("Rich text content using Kria Editor v2")
    
    def __init__(self, config=None, sanitize=True, *args, **kwargs):
        """
        Initialize the v2 field.
        
        Args:
            config: Widget configuration dict for v2 features
            sanitize: Whether to sanitize HTML content (default: True)
        """
        self.config = config or {}
        self.sanitize = sanitize
        
        # Set default widget configuration for v2
        default_config = {
            'version': 'v2',
            'height': 400,
            'toolbar': [
                'undo', 'redo', '|',
                'bold', 'italic', 'underline', 'highlight', '|',
                'h1', 'h2', 'h3', 'p', '|',
                'ul', 'ol', 'checklist', '|',
                'link', 'image', 'video', 'table', '|',
                'quote', 'code', 'collapsible', '|',
                'templates', 'insertSnippet', '|',
                'findReplace', 'wordCount', 'fullscreen'
            ],
            'features': {
                'dragDrop': True,
                'imageResize': True,
                'tableAdvanced': True,
                'wordCount': True,
                'findReplace': True,
                'templates': True,
                'snippets': True
            }
        }
        
        self.config = {**default_config, **self.config}
        super().__init__(*args, **kwargs)
    
    def formfield(self, **kwargs):
        """Return a form field for this model field."""
        defaults = {
            'form_class': KriaEditorFormField,
            'widget': KriaEditorV2Widget(config=self.config),
            'sanitize': self.sanitize,
        }
        defaults.update(kwargs)
        return super().formfield(**defaults)
    
    def pre_save(self, model_instance, add):
        """Process content before saving to database."""
        value = getattr(model_instance, self.attname)
        
        if value and self.sanitize:
            # Sanitize HTML content while preserving v2 features
            value = sanitize_html(value, allow_v2_features=True)
            setattr(model_instance, self.attname, value)
        
        return super().pre_save(model_instance, add)
    
    def validate(self, value, model_instance):
        """Validate the field value."""
        super().validate(value, model_instance)
        
        if value:
            # Check for maximum length if specified
            if self.max_length:
                # Count text content, not HTML
                text_content = strip_tags(value)
                if len(text_content) > self.max_length:
                    raise exceptions.ValidationError(
                        _('Content is too long. Maximum %(max_length)d characters allowed, but got %(length)d.'),
                        code='max_length',
                        params={'max_length': self.max_length, 'length': len(text_content)}
                    )


class KriaEditorV2JSONField(models.JSONField):
    """
    A JSON field that stores rich content and metadata from Kria Editor v2.
    
    Stores:
    - content: The HTML content
    - word_count: Number of words
    - character_count: Number of characters
    - reading_time: Estimated reading time
    - features_used: List of v2 features used in the content
    - templates_used: Templates used in the content
    - last_modified: Timestamp of last modification
    """
    
    description = _("Rich text content with metadata using Kria Editor v2")
    
    def __init__(self, config=None, sanitize=True, *args, **kwargs):
        """
        Initialize the v2 JSON field.
        
        Args:
            config: Widget configuration dict for v2 features
            sanitize: Whether to sanitize HTML content (default: True)
        """
        self.config = config or {}
        self.sanitize = sanitize
        
        # Enhanced v2 configuration for JSON field
        default_config = {
            'version': 'v2',
            'height': 450,
            'toolbar': [
                'undo', 'redo', '|',
                'bold', 'italic', 'underline', 'highlight', 'subscript', 'superscript', '|',
                'h1', 'h2', 'h3', 'h4', 'p', '|',
                'fontFamily', 'fontSize', 'fontColor', '|',
                'ul', 'ol', 'checklist', 'indent', 'outdent', '|',
                'link', 'image', 'video', 'table', '|',
                'quote', 'code', 'collapsible', '|',
                'templates', 'insertSnippet', '|',
                'findReplace', 'wordCount', 'toggleSource', 'fullscreen'
            ],
            'features': {
                'dragDrop': True,
                'imageResize': True,
                'tableAdvanced': True,
                'wordCount': True,
                'findReplace': True,
                'templates': True,
                'snippets': True,
                'collaboration': False,
                'autosave': True
            }
        }
        
        self.config = {**default_config, **self.config}
        super().__init__(*args, **kwargs)
    
    def formfield(self, **kwargs):
        """Return a form field for this model field."""
        defaults = {
            'form_class': KriaEditorFormField,
            'widget': KriaEditorV2Widget(config=self.config),
            'sanitize': self.sanitize,
        }
        defaults.update(kwargs)
        return super().formfield(**defaults)
    
    def pre_save(self, model_instance, add):
        """Process content before saving to database."""
        value = getattr(model_instance, self.attname)
        
        if isinstance(value, str):
            # Convert string to JSON structure
            content = value
        elif isinstance(value, dict) and 'content' in value:
            content = value['content']
        else:
            content = str(value) if value else ''
        
        if content and self.sanitize:
            content = sanitize_html(content, allow_v2_features=True)
        
        # Create enhanced JSON structure with v2 metadata
        enhanced_value = self._create_content_metadata(content)
        setattr(model_instance, self.attname, enhanced_value)
        
        return super().pre_save(model_instance, add)
    
    def _create_content_metadata(self, content):
        """Create content metadata for v2 features."""
        from datetime import datetime
        
        if not content:
            return {
                'content': '',
                'word_count': 0,
                'character_count': 0,
                'reading_time': 0,
                'features_used': [],
                'templates_used': [],
                'last_modified': datetime.now().isoformat()
            }
        
        # Analyze content for v2 features
        features_used = []
        templates_used = []
        
        # Check for v2 features in content
        v2_features = {
            'highlight': 'wysiwyg-highlight',
            'checklist': 'wysiwyg-checklist',
            'collapsible': 'wysiwyg-collapsible',
            'advanced_table': 'wysiwyg-table-advanced',
            'video_embed': 'wysiwyg-video-embed',
            'subscript': '<sub>',
            'superscript': '<sup>',
        }
        
        for feature_name, feature_marker in v2_features.items():
            if feature_marker in content:
                features_used.append(feature_name)
        
        # Count words and characters
        word_count = count_words(content)
        character_count = len(strip_tags(content))
        reading_time = max(1, round(word_count / 200))  # 200 words per minute
        
        return {
            'content': content,
            'word_count': word_count,
            'character_count': character_count,
            'reading_time': reading_time,
            'features_used': features_used,
            'templates_used': templates_used,
            'last_modified': datetime.now().isoformat()
        }
    
    def value_to_string(self, obj):
        """Convert field value to string for serialization."""
        value = self.value_from_object(obj)
        if isinstance(value, dict) and 'content' in value:
            return value['content']
        return str(value) if value else ''


class KriaEditorV2CollaborativeField(KriaEditorV2JSONField):
    """
    A collaborative version of the v2 JSON field with real-time editing support.
    
    Extends the JSON field with:
    - User tracking and attribution
    - Change history and revisions
    - Comments and mentions
    - Collaborative editing metadata
    """
    
    description = _("Collaborative rich text content using Kria Editor v2")
    
    def __init__(self, config=None, *args, **kwargs):
        """Initialize the collaborative v2 field."""
        # Collaborative configuration
        collab_config = {
            'version': 'v2',
            'height': 500,
            'collaboration': {
                'enabled': True,
                'trackChanges': True,
                'allowComments': True,
                'allowMentions': True
            },
            'features': {
                'dragDrop': True,
                'imageResize': True,
                'tableAdvanced': True,
                'wordCount': True,
                'findReplace': True,
                'templates': True,
                'snippets': True,
                'collaboration': True,
                'autosave': True,
                'versionHistory': True
            }
        }
        
        if config:
            collab_config.update(config)
        
        super().__init__(config=collab_config, *args, **kwargs)
    
    def _create_content_metadata(self, content):
        """Create enhanced metadata for collaborative features."""
        metadata = super()._create_content_metadata(content)
        
        # Add collaborative metadata
        metadata.update({
            'revision_count': 1,
            'contributors': [],
            'comments': [],
            'mentions': [],
            'change_history': [],
            'collaboration_enabled': True
        })
        
        return metadata