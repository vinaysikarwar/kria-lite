from django.apps import AppConfig


class DjangoKriaEditorConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'django_kria_editor'
    verbose_name = 'Django Kria Editor'
    
    def ready(self):
        """
        Import signal handlers when the app is ready.
        """
        try:
            import django_kria_editor.signals  # noqa
        except ImportError:
            pass