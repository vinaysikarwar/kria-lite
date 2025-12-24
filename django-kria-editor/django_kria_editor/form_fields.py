"""
Django form fields for Kria Editor.
"""

from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from .widgets import KriaEditorWidget, KriaEditorAdminWidget
from .utils import sanitize_html, get_word_count


class KriaEditorFormField(forms.CharField):
    """
    A form field that uses the Kria Editor widget.
    """
    
    widget = KriaEditorWidget
    
    def __init__(self, config=None, **kwargs):
        self.config = config or {}
        
        # Set default widget
        if 'widget' not in kwargs:
            kwargs['widget'] = self.widget(config=self.config)
        
        super().__init__(**kwargs)
    
    def clean(self, value):
        """
        Clean and validate the field value.
        """
        value = super().clean(value)
        
        if value:
            # Sanitize HTML content
            from .conf import get_config
            config = get_config()
            
            if config.get('SANITIZE_HTML', True):
                value = sanitize_html(value)
            
            # Validate minimum word count if specified
            min_words = self.config.get('min_words')
            if min_words and get_word_count(value) < min_words:
                raise ValidationError(
                    _('Content must have at least %(min_words)d words.'),
                    code='min_words',
                    params={'min_words': min_words}
                )
            
            # Validate maximum word count if specified
            max_words = self.config.get('max_words')
            if max_words and get_word_count(value) > max_words:
                raise ValidationError(
                    _('Content must have at most %(max_words)d words.'),
                    code='max_words',
                    params={'max_words': max_words}
                )
        
        return value


class KriaEditorAdminFormField(KriaEditorFormField):
    """
    A form field that uses the Kria Editor admin widget.
    """
    
    widget = KriaEditorAdminWidget