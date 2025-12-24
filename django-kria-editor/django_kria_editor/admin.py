"""
Django admin integration for Kria Editor.
"""

from django.contrib import admin
from django.forms import Media

from .widgets import KriaEditorAdminWidget


class KriaEditorAdminMixin:
    """
    Mixin class to add Kria Editor support to Django admin.
    
    Usage:
        @admin.register(MyModel)
        class MyModelAdmin(KriaEditorAdminMixin, admin.ModelAdmin):
            kria_editor_fields = ['content', 'description']
    """
    
    kria_editor_fields = []
    
    def formfield_for_dbfield(self, db_field, request, **kwargs):
        """
        Override form field generation to use Kria Editor for specified fields.
        """
        if db_field.name in self.kria_editor_fields:
            kwargs['widget'] = KriaEditorAdminWidget()
        
        return super().formfield_for_dbfield(db_field, request, **kwargs)
    
    class Media:
        """
        Include necessary media files for Kria Editor in admin.
        """
        css = {
            'all': (
                'django_kria_editor/css/kria-editor.css',
                'django_kria_editor/css/admin.css',
            )
        }
        # JavaScript will be added dynamically by the widget


class KriaEditorAdmin(KriaEditorAdminMixin, admin.ModelAdmin):
    """
    Base admin class with Kria Editor integration.
    
    Usage:
        @admin.register(MyModel)
        class MyModelAdmin(KriaEditorAdmin):
            kria_editor_fields = ['content']
    """
    pass


class KriaEditorStackedInline(KriaEditorAdminMixin, admin.StackedInline):
    """
    Stacked inline admin with Kria Editor support.
    """
    pass


class KriaEditorTabularInline(KriaEditorAdminMixin, admin.TabularInline):
    """
    Tabular inline admin with Kria Editor support.
    """
    pass