# Kria Editor v2 Django Integration Guide

## 🚀 Getting Started with v2 Enhanced Edition

The Kria Editor v2 provides advanced features like enhanced text formatting, interactive checklists, collapsible sections, advanced tables, video embeds, templates, and more.

## 📦 Available Widgets

### 1. KriaEditorV2Widget (Standard)
Full-featured v2 editor with all enhancements:

```python
from django_kria_editor.widgets_v2 import KriaEditorV2Widget

class BlogPostForm(forms.ModelForm):
    content = forms.CharField(
        widget=KriaEditorV2Widget(config={
            'height': 500,
            'toolbar': [
                'undo', 'redo', '|',
                'bold', 'italic', 'underline', 'highlight', 'subscript', 'superscript', '|',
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
        })
    )
```

### 2. KriaEditorV2AdminWidget (Admin Optimized)
Streamlined for Django admin interface:

```python
from django_kria_editor.widgets_v2 import KriaEditorV2AdminWidget

class BlogPostAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.TextField: {'widget': KriaEditorV2AdminWidget},
    }
```

### 3. KriaEditorV2MinimalWidget (Lightweight)
Essential features only:

```python
from django_kria_editor.widgets_v2 import KriaEditorV2MinimalWidget

class CommentForm(forms.ModelForm):
    content = forms.CharField(
        widget=KriaEditorV2MinimalWidget(config={
            'height': 200,
            'toolbar': ['bold', 'italic', 'link', 'image']
        })
    )
```

### 4. KriaEditorV2CollaborativeWidget (Team Features)
Enhanced for collaboration:

```python
from django_kria_editor.widgets_v2 import KriaEditorV2CollaborativeWidget

class DocumentForm(forms.ModelForm):
    content = forms.CharField(
        widget=KriaEditorV2CollaborativeWidget(
            user_id='user_123',
            user_name='John Doe',
            config={
                'collaboration': {
                    'enabled': True,
                    'userId': 'user_123',
                    'userName': 'John Doe'
                }
            }
        )
    )
```

## 🗃️ Model Fields

### 1. KriaEditorV2Field (Enhanced Text Field)
```python
from django_kria_editor.fields_v2 import KriaEditorV2Field

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = KriaEditorV2Field(
        config={
            'height': 450,
            'features': {
                'wordCount': True,
                'templates': True,
                'snippets': True
            }
        },
        sanitize=True
    )
```

### 2. KriaEditorV2JSONField (Metadata Storage)
```python
from django_kria_editor.fields_v2 import KriaEditorV2JSONField

class Document(models.Model):
    title = models.CharField(max_length=200)
    content = KriaEditorV2JSONField(
        config={
            'features': {
                'wordCount': True,
                'findReplace': True,
                'templates': True,
                'autosave': True
            }
        }
    )
    
    def get_word_count(self):
        if isinstance(self.content, dict):
            return self.content.get('word_count', 0)
        return 0
    
    def get_reading_time(self):
        if isinstance(self.content, dict):
            return self.content.get('reading_time', 0)
        return 0
```

### 3. KriaEditorV2CollaborativeField (Team Editing)
```python
from django_kria_editor.fields_v2 import KriaEditorV2CollaborativeField

class TeamDocument(models.Model):
    title = models.CharField(max_length=200)
    content = KriaEditorV2CollaborativeField()
    
    def get_contributors(self):
        if isinstance(self.content, dict):
            return self.content.get('contributors', [])
        return []
```

## 🎨 Advanced Configuration

### Custom Templates
```python
config = {
    'templates': [
        {
            'name': 'Meeting Notes',
            'description': 'Template for meeting minutes',
            'content': '''
                <h2>📋 Meeting Notes</h2>
                <p><strong>Date:</strong> </p>
                <p><strong>Attendees:</strong></p>
                <ul class="wysiwyg-checklist">
                    <li>Participant 1</li>
                    <li>Participant 2</li>
                </ul>
                <h3>Action Items</h3>
                <ul class="wysiwyg-checklist">
                    <li>Action item 1</li>
                    <li>Action item 2</li>
                </ul>
            '''
        },
        {
            'name': 'Project Status',
            'description': 'Weekly project update template',
            'content': '''
                <h2>📊 Project Status Report</h2>
                <div class="wysiwyg-collapsible open">
                    <div class="wysiwyg-collapsible-header">✅ Completed This Week</div>
                    <div class="wysiwyg-collapsible-content">
                        <ul class="wysiwyg-checklist">
                            <li class="checked">Completed task 1</li>
                        </ul>
                    </div>
                </div>
            '''
        }
    ]
}
```

### Custom Snippets
```python
config = {
    'snippets': [
        {
            'name': '💡 Tip Box',
            'description': 'Highlighted information box',
            'content': '<div style="background:#dbeafe;border-left:4px solid #3b82f6;padding:12px;border-radius:6px;margin:8px 0;">💡 <strong>Tip:</strong> Your helpful tip here</div>'
        },
        {
            'name': '⚠️ Warning Box',
            'description': 'Warning message box',
            'content': '<div style="background:#fef3c7;border-left:4px solid #f59e0b;padding:12px;border-radius:6px;margin:8px 0;">⚠️ <strong>Warning:</strong> Important notice here</div>'
        }
    ]
}
```

## 🔧 Features Overview

### Enhanced Text Formatting
- **Highlighting**: Multiple highlight colors
- **Subscript/Superscript**: H₂O, E=mc²
- **Advanced typography**: Line height, font families

### Interactive Elements
- **Checklists**: Clickable checkboxes ☐ ☑
- **Collapsible sections**: Expandable content blocks
- **Advanced tables**: Headers, striping, hover effects

### Media Support
- **Video embeds**: YouTube, Vimeo integration
- **Image resize**: Drag handles for inline resizing
- **Drag & drop**: File upload support

### Productivity Features
- **Find & Replace**: Search and replace with highlighting
- **Word count**: Real-time statistics
- **Templates**: Reusable content structures
- **Snippets**: Quick content blocks

### Collaboration (Collaborative widgets)
- **User tracking**: Author attribution
- **Comments**: Inline commenting system
- **Mentions**: @user notifications
- **Change history**: Revision tracking

## 🎯 Usage Examples

### Basic Blog Post
```python
class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    excerpt = KriaEditorV2Field(
        config={
            'height': 200,
            'toolbar': ['bold', 'italic', 'highlight', 'link']
        }
    )
    content = KriaEditorV2Field(
        config={
            'height': 500,
            'features': {
                'wordCount': True,
                'templates': True,
                'findReplace': True
            }
        }
    )
```

### Team Documentation
```python
class TeamDoc(models.Model):
    title = models.CharField(max_length=200)
    content = KriaEditorV2CollaborativeField(
        config={
            'collaboration': {
                'enabled': True,
                'allowComments': True,
                'trackChanges': True
            }
        }
    )
```

### Knowledge Base Article
```python
class KBArticle(models.Model):
    title = models.CharField(max_length=200)
    content = KriaEditorV2JSONField(
        config={
            'templates': [
                {
                    'name': 'FAQ Template',
                    'content': '<h2>❓ Frequently Asked Question</h2><div class="wysiwyg-collapsible"><div class="wysiwyg-collapsible-header">Question</div><div class="wysiwyg-collapsible-content"><p>Answer goes here...</p></div></div>'
                }
            ]
        }
    )
```

## 🛠️ Troubleshooting

### Copy/Paste Issues
If you encounter selector errors, ensure you're using the fixed version of the v2 JavaScript file with improved HTML sanitization.

### Widget Not Loading
Make sure the v2 CSS and JS files are properly included:
```python
class Media:
    css = {'all': ('django_kria_editor/css/kria-editor-v2.css',)}
    js = ('django_kria_editor/js/kria.editor.v2.js',)
```

### Feature Not Working
Check that the feature is enabled in the widget configuration:
```python
config = {
    'features': {
        'wordCount': True,
        'findReplace': True,
        'templates': True
    }
}
```

## 🎉 Ready to Use!

The v2 widgets provide a comprehensive rich text editing experience with advanced features while maintaining the simplicity and performance of the original Kria Editor.

Choose the appropriate widget based on your needs:
- **Standard**: Full features for content creation
- **Admin**: Optimized for Django admin
- **Minimal**: Lightweight for simple editing
- **Collaborative**: Enhanced for team work