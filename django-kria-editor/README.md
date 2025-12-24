# Django Kria Editor

[![PyPI version](https://badge.fury.io/py/django-kria-editor.svg)](https://badge.fury.io/py/django-kria-editor)
[![Python versions](https://img.shields.io/pypi/pyversions/django-kria-editor.svg)](https://pypi.org/project/django-kria-editor/)
[![Django versions](https://img.shields.io/pypi/djversions/django-kria-editor.svg)](https://pypi.org/project/django-kria-editor/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A Django integration for **Kria Lite WYSIWYG Editor** - a lightweight, dependency-free rich text editor built with vanilla JavaScript.

## 🚀 Features

- **Zero JavaScript Dependencies**: Built with vanilla JS, no jQuery or other frameworks required
- **Lightweight**: Only ~3-6KB minified + gzipped
- **Django Integration**: Seamless integration with Django forms and models  
- **Multiple Editor Versions**: Basic, Advanced (v2), and Enterprise editions
- **Image Upload**: Built-in support for image uploads with progress tracking
- **Cloud Storage**: Support for AWS S3, Azure Blob Storage, Google Cloud Storage
- **Form Fields**: Custom Django form fields and widgets
- **Template Tags**: Easy template integration
- **Admin Integration**: Works seamlessly with Django Admin
- **Customizable**: Extensive configuration options
- **Mobile Friendly**: Responsive design with touch support

## 📦 Installation

Install from PyPI:

```bash
pip install django-kria-editor
```

Or install with cloud storage support:

```bash
# For AWS S3
pip install django-kria-editor[s3]

# For Azure Blob Storage  
pip install django-kria-editor[azure]

# For Google Cloud Storage
pip install django-kria-editor[gcs]

# For development
pip install django-kria-editor[dev]
```

## ⚙️ Setup

1. Add `django_kria_editor` to your `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # ... your other apps
    'django_kria_editor',
]
```

2. Include the URLs in your project:

```python
from django.urls import path, include

urlpatterns = [
    # ... your other URLs
    path('kria-editor/', include('django_kria_editor.urls')),
]
```

3. Run migrations (if using built-in image models):

```bash
python manage.py migrate django_kria_editor
```

4. Configure settings (optional):

```python
# settings.py
KRIA_EDITOR = {
    'VERSION': 'advanced',  # 'basic', 'advanced', 'enterprise'
    'UPLOAD_PATH': 'kria-uploads/',
    'MAX_FILE_SIZE': 5 * 1024 * 1024,  # 5MB
    'ALLOWED_EXTENSIONS': ['jpg', 'jpeg', 'png', 'gif', 'webp'],
    'ENABLE_THUMBNAILS': True,
    'THUMBNAIL_SIZES': [(150, 150), (300, 300)],
    'USE_CLOUD_STORAGE': False,
    'SANITIZE_HTML': True,
    'TOOLBAR_CONFIG': 'default',  # 'minimal', 'default', 'full'
}
```

## 🎯 Quick Start

### 1. Using in Django Forms

```python
from django import forms
from django_kria_editor.fields import KriaEditorField
from django_kria_editor.widgets import KriaEditorWidget

class ArticleForm(forms.Form):
    title = forms.CharField(max_length=200)
    content = KriaEditorField()
    
    # Or with custom widget configuration
    description = forms.CharField(
        widget=KriaEditorWidget(
            config={
                'height': 300,
                'toolbar': 'minimal',
                'uploadUrl': '/kria-editor/upload/',
            }
        )
    )
```

### 2. Using in Django Models

```python
from django.db import models
from django_kria_editor.fields import KriaEditorField

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = KriaEditorField(
        config={
            'height': 400,
            'toolbar': 'full',
            'autosave': True,
        }
    )
    created_at = models.DateTimeField(auto_now_add=True)
```

### 3. Using in Templates

Load the template tags and include the editor:

```html
{% load kria_editor_tags %}

<!DOCTYPE html>
<html>
<head>
    <title>My Article</title>
    {% kria_editor_media %}
</head>
<body>
    <form method="post">
        {% csrf_token %}
        {{ form.title }}
        
        <!-- Basic editor -->
        {% kria_editor form.content %}
        
        <!-- Advanced editor with custom config -->
        {% kria_editor form.description config='{"height": 300, "toolbar": "minimal"}' %}
        
        <button type="submit">Save Article</button>
    </form>
</body>
</html>
```

### 4. Direct Template Usage

```html
{% load kria_editor_tags %}

<!DOCTYPE html>
<html>
<head>
    {% kria_editor_media %}
</head>
<body>
    <textarea id="my-editor" name="content">
        <h1>Welcome to Kria Editor!</h1>
        <p>Start typing your content here...</p>
    </textarea>
    
    {% kria_editor_init '#my-editor' config='{"uploadUrl": "/kria-editor/upload/"}' %}
</body>
</html>
```

## 🛠️ Configuration

### Global Settings

Configure the editor globally in your Django settings:

```python
KRIA_EDITOR = {
    # Editor version: 'basic', 'advanced', 'enterprise'
    'VERSION': 'advanced',
    
    # Upload settings
    'UPLOAD_PATH': 'kria-uploads/',
    'MAX_FILE_SIZE': 10 * 1024 * 1024,  # 10MB
    'ALLOWED_EXTENSIONS': ['jpg', 'jpeg', 'png', 'gif', 'webp', 'svg'],
    
    # Image processing
    'ENABLE_THUMBNAILS': True,
    'THUMBNAIL_SIZES': [(150, 150), (300, 300), (600, 400)],
    'IMAGE_QUALITY': 85,
    
    # Cloud storage
    'USE_CLOUD_STORAGE': False,
    'STORAGE_BACKEND': 'default',  # or 's3', 'azure', 'gcs'
    
    # Security
    'SANITIZE_HTML': True,
    'ALLOWED_TAGS': ['p', 'br', 'strong', 'em', 'u', 'h1', 'h2', 'h3', 'ul', 'ol', 'li', 'a', 'img'],
    'ALLOWED_ATTRIBUTES': {'a': ['href'], 'img': ['src', 'alt', 'width', 'height']},
    
    # UI Configuration
    'TOOLBAR_CONFIG': 'default',
    'THEME': 'default',  # 'default', 'dark', 'minimal'
    'HEIGHT': 400,
    'ENABLE_AUTOSAVE': True,
    'AUTOSAVE_INTERVAL': 30,  # seconds
    
    # Advanced features (enterprise version)
    'ENABLE_COLLABORATION': False,
    'ENABLE_COMMENTS': False,
    'ENABLE_TRACK_CHANGES': False,
    'ENABLE_VERSION_HISTORY': False,
}
```

### Widget-Level Configuration

```python
from django_kria_editor.widgets import KriaEditorWidget

widget = KriaEditorWidget(
    config={
        'height': 500,
        'toolbar': ['bold', 'italic', 'underline', '|', 
                   'h1', 'h2', 'h3', '|',
                   'bulletedList', 'numberedList', '|',
                   'link', 'image', 'table'],
        'uploadUrl': '/custom-upload/',
        'uploadFieldName': 'file',
        'autosave': True,
        'autosaveKey': 'article-{id}',
        'theme': 'dark',
        'sanitize': True,
        'placeholder': 'Start writing your article...',
    }
)
```

## 📋 Editor Versions

### Basic Editor
- Essential formatting tools
- Lightweight (~3KB)
- Perfect for simple content

```python
KRIA_EDITOR = {
    'VERSION': 'basic',
    'TOOLBAR_CONFIG': 'minimal',
}
```

### Advanced Editor (v2)
- All basic features
- Find & Replace
- Advanced formatting
- Smart quotes and typography
- Enhanced mobile support

```python
KRIA_EDITOR = {
    'VERSION': 'advanced',
    'TOOLBAR_CONFIG': 'default',
}
```

### Enterprise Editor
- All advanced features
- Real-time collaboration
- Comments and suggestions
- Track changes
- Version history
- Advanced analytics
- Workflow management

```python
KRIA_EDITOR = {
    'VERSION': 'enterprise',
    'TOOLBAR_CONFIG': 'full',
    'ENABLE_COLLABORATION': True,
    'ENABLE_COMMENTS': True,
    'ENABLE_TRACK_CHANGES': True,
}
```

## 🖼️ Image Upload

### Basic Setup

The package includes a built-in upload view:

```python
# URLs are automatically included when you add django_kria_editor.urls
# Default upload URL: /kria-editor/upload/
```

### Custom Upload Handler

```python
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django_kria_editor.utils import handle_upload

@csrf_exempt
def custom_upload(request):
    if request.method == 'POST':
        try:
            result = handle_upload(request)
            return JsonResponse(result)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Invalid request'}, status=405)
```

### Cloud Storage Integration

#### AWS S3

```python
# settings.py
KRIA_EDITOR = {
    'USE_CLOUD_STORAGE': True,
    'STORAGE_BACKEND': 's3',
}

DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
AWS_ACCESS_KEY_ID = 'your-access-key'
AWS_SECRET_ACCESS_KEY = 'your-secret-key'
AWS_STORAGE_BUCKET_NAME = 'your-bucket'
AWS_S3_REGION_NAME = 'us-east-1'
```

#### Azure Blob Storage

```python
# settings.py
KRIA_EDITOR = {
    'USE_CLOUD_STORAGE': True,
    'STORAGE_BACKEND': 'azure',
}

DEFAULT_FILE_STORAGE = 'storages.backends.azure_storage.AzureStorage'
AZURE_ACCOUNT_NAME = 'your-account'
AZURE_ACCOUNT_KEY = 'your-key'
AZURE_CONTAINER = 'media'
```

## 🎨 Customization

### Custom Toolbar

```python
from django_kria_editor.widgets import KriaEditorWidget

# Minimal toolbar
widget = KriaEditorWidget(config={
    'toolbar': ['bold', 'italic', '|', 'link', 'image']
})

# Full toolbar
widget = KriaEditorWidget(config={
    'toolbar': ['bold', 'italic', 'underline', 'strikethrough', '|',
               'h1', 'h2', 'h3', 'paragraph', '|',
               'alignLeft', 'alignCenter', 'alignRight', '|',
               'bulletedList', 'numberedList', 'outdent', 'indent', '|',
               'link', 'image', 'table', 'horizontalRule', '|',
               'codeBlock', 'quote', 'toggleSource', 'fullscreen']
})
```

### Custom CSS

```css
/* Override editor styles */
.kria-editor {
    border: 2px solid #007cba;
    border-radius: 8px;
}

.kria-toolbar {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.kria-toolbar button {
    color: white;
}

.kria-editor-content {
    font-family: 'Georgia', serif;
    line-height: 1.6;
}
```

### Custom JavaScript

```html
<script>
document.addEventListener('DOMContentLoaded', function() {
    // Customize editor after initialization
    window.kriaEditorInstances = window.kriaEditorInstances || [];
    
    window.kriaEditorInstances.forEach(function(editor) {
        // Add custom event listeners
        editor.on('change', function() {
            console.log('Content changed:', editor.getHTML());
        });
        
        editor.on('image-upload-start', function() {
            console.log('Image upload started');
        });
        
        editor.on('image-upload-complete', function(url) {
            console.log('Image uploaded:', url);
        });
    });
});
</script>
```

## 🔧 Advanced Usage

### Django Admin Integration

```python
from django.contrib import admin
from django_kria_editor.admin import KriaEditorAdminMixin
from .models import Article

@admin.register(Article)
class ArticleAdmin(KriaEditorAdminMixin, admin.ModelAdmin):
    kria_editor_fields = ['content', 'description']
    list_display = ['title', 'created_at']
    
    class Media:
        css = {
            'all': ('admin/css/custom-kria.css',)
        }
```

### Model with Rich Text Processing

```python
from django.db import models
from django.utils.html import strip_tags
from django_kria_editor.fields import KriaEditorField
from django_kria_editor.utils import sanitize_html

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = KriaEditorField()
    excerpt = models.TextField(blank=True)
    
    def save(self, *args, **kwargs):
        # Auto-generate excerpt from content
        if not self.excerpt:
            plain_text = strip_tags(self.content)
            self.excerpt = plain_text[:200] + '...' if len(plain_text) > 200 else plain_text
        
        # Sanitize content
        self.content = sanitize_html(self.content)
        
        super().save(*args, **kwargs)
    
    def get_word_count(self):
        return len(strip_tags(self.content).split())
    
    def get_reading_time(self):
        words = self.get_word_count()
        return max(1, words // 200)  # Assume 200 words per minute
```

### Custom Form with Validation

```python
from django import forms
from django.core.exceptions import ValidationError
from django_kria_editor.fields import KriaEditorField
from django_kria_editor.utils import sanitize_html, extract_images

class ArticleForm(forms.Form):
    title = forms.CharField(max_length=200)
    content = KriaEditorField(
        help_text="Write your article content here. You can add images, links, and formatting.",
        config={
            'height': 500,
            'placeholder': 'Start writing your amazing article...',
            'autosave': True,
            'uploadUrl': '/kria-editor/upload/',
        }
    )
    
    def clean_content(self):
        content = self.cleaned_data['content']
        
        # Ensure minimum content length
        plain_text = strip_tags(content).strip()
        if len(plain_text) < 100:
            raise ValidationError("Article content must be at least 100 characters long.")
        
        # Sanitize HTML
        content = sanitize_html(content)
        
        # Check for images
        images = extract_images(content)
        if len(images) > 10:
            raise ValidationError("Maximum 10 images allowed per article.")
        
        return content
```

## 🧪 Testing

Run the test suite:

```bash
# Install development dependencies
pip install django-kria-editor[dev]

# Run tests
python -m pytest

# Run tests with coverage
python -m pytest --cov=django_kria_editor

# Run specific test
python -m pytest tests/test_widgets.py::TestKriaEditorWidget
```

## 📚 API Reference

### Fields

#### `KriaEditorField`

A Django model field that stores rich text content.

```python
class KriaEditorField(models.TextField):
    def __init__(self, config=None, **kwargs):
        self.config = config or {}
        super().__init__(**kwargs)
```

### Widgets

#### `KriaEditorWidget`

A Django form widget that renders the Kria Editor.

```python
class KriaEditorWidget(forms.Textarea):
    def __init__(self, config=None, **kwargs):
        self.config = config or {}
        super().__init__(**kwargs)
```

### Template Tags

#### `{% kria_editor_media %}`

Includes the necessary CSS and JavaScript files.

#### `{% kria_editor field %}`

Renders a form field with the Kria Editor.

#### `{% kria_editor_init selector config %}`

Initializes the editor on existing HTML elements.

### Utilities

#### `sanitize_html(html_content)`

Sanitizes HTML content using the configured allowed tags and attributes.

#### `handle_upload(request)`

Handles image upload requests and returns the upload result.

#### `extract_images(html_content)`

Extracts image URLs from HTML content.

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built on top of the excellent [Kria Lite WYSIWYG Editor](https://github.com/vinaysikarwar/kria-lite)
- Inspired by Django's simple and elegant design philosophy
- Thanks to all contributors and the Django community

## 📞 Support

- 📖 [Documentation](https://github.com/vinaysikarwar/django-kria-editor#readme)
- 🐛 [Issue Tracker](https://github.com/vinaysikarwar/django-kria-editor/issues)
- 💬 [Discussions](https://github.com/vinaysikarwar/django-kria-editor/discussions)
- 🌟 [Demo Site](https://vinaysikarwar.github.io/kria-lite/)

---

Made with ❤️ by the Kria Editor Team