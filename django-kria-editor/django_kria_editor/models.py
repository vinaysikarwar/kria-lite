"""
Django models for Kria Editor package.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _

from .fields import KriaEditorField


class KriaEditorUpload(models.Model):
    """
    Model to track uploaded files through Kria Editor.
    """
    
    name = models.CharField(_("Name"), max_length=255)
    file = models.FileField(_("File"), upload_to='kria-uploads/')
    content_type = models.CharField(_("Content Type"), max_length=100, blank=True)
    size = models.PositiveIntegerField(_("Size"), help_text=_("File size in bytes"))
    uploaded_at = models.DateTimeField(_("Uploaded At"), auto_now_add=True)
    uploaded_by = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Uploaded By")
    )
    
    class Meta:
        verbose_name = _("Kria Editor Upload")
        verbose_name_plural = _("Kria Editor Uploads")
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return self.name
    
    @property
    def url(self):
        """Get the URL of the uploaded file."""
        return self.file.url if self.file else ''
    
    @property
    def is_image(self):
        """Check if the uploaded file is an image."""
        if self.content_type:
            return self.content_type.startswith('image/')
        return False


class KriaEditorContent(models.Model):
    """
    Abstract base model for content that uses Kria Editor.
    """
    
    title = models.CharField(_("Title"), max_length=200)
    content = KriaEditorField(_("Content"))
    created_at = models.DateTimeField(_("Created At"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Updated At"), auto_now=True)
    
    class Meta:
        abstract = True
    
    def __str__(self):
        return self.title
    
    @property
    def word_count(self):
        """Get word count of the content."""
        from .utils import get_word_count
        return get_word_count(self.content)
    
    @property
    def reading_time(self):
        """Get estimated reading time in minutes."""
        from .utils import get_reading_time
        return get_reading_time(self.content)
    
    @property
    def excerpt(self):
        """Get a plain text excerpt of the content."""
        from django.utils.html import strip_tags
        plain_text = strip_tags(self.content)
        return plain_text[:200] + '...' if len(plain_text) > 200 else plain_text