"""
Django model fields for Kria Editor.
"""

import json
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _

from .conf import get_config
from .utils import sanitize_html
from .widgets import KriaEditorWidget


class KriaEditorField(models.TextField):
    """
    A TextField that uses KriaEditorWidget and provides HTML sanitization.
    """
    
    description = _("Rich text field with Kria Editor")
    
    def __init__(self, config=None, *args, **kwargs):
        self.config = config or {}
        super().__init__(*args, **kwargs)
    
    def formfield(self, **kwargs):
        """
        Return a Django form field for this model field.
        """
        defaults = {
            'widget': KriaEditorWidget(config=self.config),
        }
        defaults.update(kwargs)
        return super().formfield(**defaults)
    
    def validate(self, value, model_instance):
        """
        Validate the field value.
        """
        super().validate(value, model_instance)
        
        if value and get_config().get('SANITIZE_HTML', True):
            # Validate HTML content
            try:
                sanitize_html(value)
            except Exception as e:
                raise ValidationError(
                    _('Invalid HTML content: %(error)s'),
                    code='invalid_html',
                    params={'error': str(e)}
                )
    
    def pre_save(self, model_instance, add):
        """
        Sanitize HTML content before saving to database.
        """
        value = getattr(model_instance, self.attname)
        
        if value and get_config().get('SANITIZE_HTML', True):
            value = sanitize_html(value)
            setattr(model_instance, self.attname, value)
        
        return super().pre_save(model_instance, add)
    
    def deconstruct(self):
        """
        Return enough information to recreate the field.
        """
        name, path, args, kwargs = super().deconstruct()
        if self.config:
            kwargs['config'] = self.config
        return name, path, args, kwargs


class KriaEditorJSONField(models.JSONField):
    """
    A JSONField that stores rich text content with metadata.
    Useful for storing additional information like edit history, comments, etc.
    """
    
    description = _("Rich text field with metadata (JSON)")
    
    def __init__(self, config=None, *args, **kwargs):
        self.config = config or {}
        super().__init__(*args, **kwargs)
    
    def formfield(self, **kwargs):
        """
        Return a Django form field for this model field.
        """
        defaults = {
            'widget': KriaEditorWidget(config=self.config),
        }
        defaults.update(kwargs)
        # We'll use a custom form field that handles JSON serialization
        return super(models.TextField, self).formfield(**defaults)
    
    def validate(self, value, model_instance):
        """
        Validate the field value.
        """
        super().validate(value, model_instance)
        
        if isinstance(value, dict):
            content = value.get('content', '')
            if content and get_config().get('SANITIZE_HTML', True):
                try:
                    sanitize_html(content)
                except Exception as e:
                    raise ValidationError(
                        _('Invalid HTML content: %(error)s'),
                        code='invalid_html',
                        params={'error': str(e)}
                    )
    
    def pre_save(self, model_instance, add):
        """
        Process value before saving.
        """
        value = getattr(model_instance, self.attname)
        
        if isinstance(value, dict):
            content = value.get('content', '')
            if content and get_config().get('SANITIZE_HTML', True):
                value['content'] = sanitize_html(content)
                setattr(model_instance, self.attname, value)
        
        return super().pre_save(model_instance, add)