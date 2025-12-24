#!/usr/bin/env python
"""
Package structure summary for Django Kria Editor.
"""

import os
from pathlib import Path

def show_tree(path, prefix="", max_depth=3, current_depth=0):
    """Display directory tree structure."""
    if current_depth > max_depth:
        return
    
    path = Path(path)
    if not path.exists():
        return
    
    items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
    
    for i, item in enumerate(items):
        is_last = i == len(items) - 1
        current_prefix = "└── " if is_last else "├── "
        print(f"{prefix}{current_prefix}{item.name}")
        
        if item.is_dir() and not item.name.startswith('.') and item.name not in ['__pycache__', 'node_modules']:
            next_prefix = prefix + ("    " if is_last else "│   ")
            show_tree(item, next_prefix, max_depth, current_depth + 1)

def main():
    """Show package structure and summary."""
    
    print("🚀 Django Kria Editor Package")
    print("=" * 50)
    print()
    
    # Show directory structure
    print("📁 Package Structure:")
    show_tree(".", max_depth=2)
    print()
    
    # Show key files
    key_files = [
        ("setup.py", "Package setup and metadata"),
        ("pyproject.toml", "Modern Python packaging configuration"),
        ("README.md", "Comprehensive documentation and usage guide"),
        ("CHANGELOG.md", "Version history and changes"),
        ("CONTRIBUTING.md", "Contribution guidelines"),
        ("LICENSE", "MIT license"),
        ("django_kria_editor/__init__.py", "Main package module"),
        ("django_kria_editor/widgets.py", "Django form widgets"),
        ("django_kria_editor/fields.py", "Django model fields"),
        ("django_kria_editor/views.py", "Upload and API views"),
        ("django_kria_editor/urls.py", "URL configuration"),
        ("django_kria_editor/admin.py", "Admin integration"),
        ("django_kria_editor/templatetags/kria_editor_tags.py", "Template tags"),
        ("django_kria_editor/static/django_kria_editor/js/", "JavaScript files"),
        ("django_kria_editor/static/django_kria_editor/css/", "CSS stylesheets"),
        ("django_kria_editor/templates/", "HTML templates"),
        ("tests/", "Test suite"),
        ("example_project/", "Example Django project"),
    ]
    
    print("📋 Key Files:")
    for file_path, description in key_files:
        status = "✅" if Path(file_path).exists() else "❌"
        print(f"  {status} {file_path:<50} - {description}")
    print()
    
    # Show features
    print("🌟 Features:")
    features = [
        "Zero JavaScript dependencies (vanilla JS)",
        "Lightweight (~3-6KB minified + gzipped)",
        "Multiple editor versions (Basic, Advanced, Enterprise)",
        "Django form fields and widgets",
        "Template tags for easy integration", 
        "Image upload with progress tracking",
        "HTML sanitization with configurable tags",
        "Django Admin integration",
        "Cloud storage support (AWS S3, Azure, GCS)",
        "Thumbnail generation for images",
        "Word count and reading time utilities",
        "Comprehensive test suite",
        "Example Django project",
        "CI/CD pipeline with GitHub Actions",
        "Mobile-friendly responsive design",
        "Dark theme support",
        "Accessibility features",
    ]
    
    for feature in features:
        print(f"  ✨ {feature}")
    print()
    
    # Show usage instructions
    print("🚀 Quick Start:")
    quick_start = [
        "1. Install: pip install django-kria-editor",
        "2. Add 'django_kria_editor' to INSTALLED_APPS",
        "3. Include URLs: path('kria-editor/', include('django_kria_editor.urls'))",
        "4. Run migrations: python manage.py migrate django_kria_editor",
        "5. Use in forms: from django_kria_editor.fields import KriaEditorField",
        "6. Add to templates: {% load kria_editor_tags %} {% kria_editor_media %}",
    ]
    
    for step in quick_start:
        print(f"  {step}")
    print()
    
    # Show publishing commands
    print("📦 Publishing Commands:")
    commands = [
        "./publish.sh                    # Build and publish to PyPI",
        "python dev_server.py            # Run development server",
        "python -m pytest                # Run tests",
        "python -m build                 # Build package",
        "python -m twine upload dist/*   # Upload to PyPI manually",
    ]
    
    for command in commands:
        print(f"  📝 {command}")
    print()
    
    # Show configuration example
    print("⚙️  Configuration Example:")
    config_example = '''
KRIA_EDITOR = {
    'VERSION': 'advanced',  # 'basic', 'advanced', 'enterprise'
    'UPLOAD_PATH': 'kria-uploads/',
    'MAX_FILE_SIZE': 5 * 1024 * 1024,  # 5MB
    'ALLOWED_EXTENSIONS': ['jpg', 'jpeg', 'png', 'gif', 'webp'],
    'SANITIZE_HTML': True,
    'TOOLBAR_CONFIG': 'default',
    'HEIGHT': 400,
    'THEME': 'default',
    'ENABLE_AUTOSAVE': True,
}
    '''
    print(config_example)
    
    print("🎉 Django Kria Editor package is ready for publication!")
    print("📚 See README.md for detailed documentation and examples.")

if __name__ == '__main__':
    main()