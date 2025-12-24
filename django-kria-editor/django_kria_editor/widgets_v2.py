"""
Django form widgets for Kria Editor v2 (Enhanced Edition).
"""

import json
from django import forms
from django.forms.renderers import get_default_renderer
from django.forms.utils import flatatt
from django.utils.html import format_html
from django.utils.safestring import mark_safe

from .conf import get_config


class KriaEditorV2Widget(forms.Textarea):
    """
    A widget that renders the Kria Editor v2 (Enhanced Edition) WYSIWYG interface.
    
    Features:
    - Enhanced text formatting (highlight, subscript, superscript)
    - Advanced tables with custom styling
    - Media support (video embeds, drag & drop images)
    - Smart lists and interactive checklists
    - Find & Replace functionality
    - Word count and real-time statistics
    - Templates and reusable snippets
    - Collaboration features
    - Image resize handles
    - Collapsible sections
    """
    
    template_name = 'django_kria_editor/widget_v2.html'
    
    class Media:
        css = {
            'all': ('django_kria_editor/css/kria-editor-v2.css',)
        }
        js = ('django_kria_editor/js/kria.editor.v2.js',)
    
    def __init__(self, attrs=None, config=None):
        """
        Initialize the v2 widget with enhanced configuration options.
        
        Args:
            attrs: HTML attributes for the textarea
            config: Widget configuration options specific to v2 features
        """
        super().__init__(attrs)
        
        # Get base configuration
        self.base_config = get_config()
        
        # v2 specific default configuration
        self.v2_config = {
            'version': 'v2',
            'height': 400,
            'maxHeight': 750,
            'placeholder': 'Start typing to explore v2 features...',
            
            # Enhanced toolbar with v2 features
            'toolbar': [
                'undo', 'redo', '|',
                'bold', 'italic', 'underline', 'strike', 'highlight', 'subscript', 'superscript', 'removeFormat', '|',
                'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', '|', 
                'fontFamily', 'fontSize', 'lineHeight', 'fontColor', 'bgColor', '|',
                'alignLeft', 'alignCenter', 'alignRight', 'alignJustify', '|',
                'ul', 'ol', 'checklist', 'indent', 'outdent', '|',
                'link', 'image', 'video', 'table', 'hr', '|',
                'code', 'quote', 'collapsible', '|',
                'findReplace', 'wordCount', '|',
                'templates', 'insertSnippet', '|',
                'toggleSource', 'fullscreen'
            ],
            
            # Enhanced features
            'features': {
                'dragDrop': True,
                'imageResize': True,
                'tableAdvanced': True,
                'wordCount': True,
                'findReplace': True,
                'collaboration': False,
                'templates': True,
                'snippets': True,
                'autosave': True
            },
            
            # Default templates
            'templates': [
                {
                    'name': 'Meeting Notes',
                    'description': 'Template for meeting minutes with agenda and action items',
                    'content': '<h2>📋 Meeting Notes</h2><p><strong>Date:</strong> </p><p><strong>Attendees:</strong></p><p><strong>Agenda:</strong></p><ul><li>Topic 1</li><li>Topic 2</li></ul><h3>Action Items</h3><ul class="wysiwyg-checklist"><li>Action item 1</li><li>Action item 2</li></ul>'
                },
                {
                    'name': 'Article Template',
                    'description': 'Professional article layout with title, introduction and sections',
                    'content': '<h1>📝 Article Title</h1><p style="font-size:18px;color:#6b7280;font-style:italic;">Write your compelling introduction here...</p><h2>Section 1</h2><p>Your content goes here...</p><h2>Conclusion</h2><p>Wrap up your article...</p>'
                },
                {
                    'name': 'Project Plan',
                    'description': 'Project planning template with phases and tasks',
                    'content': '<h2>🚀 Project Plan</h2><p><strong>Project Name:</strong></p><div class="wysiwyg-collapsible"><div class="wysiwyg-collapsible-header">Phase 1: Planning</div><div class="wysiwyg-collapsible-content"><ul class="wysiwyg-checklist"><li>Requirement gathering</li><li>Timeline creation</li></ul></div></div>'
                }
            ],
            
            # Default snippets
            'snippets': [
                {
                    'name': '💡 Tip Box',
                    'description': 'Highlighted information box for tips and helpful hints',
                    'content': '<div style="background:#dbeafe;border-left:4px solid #3b82f6;padding:12px;border-radius:6px;margin:8px 0;">💡 <strong>Tip:</strong> Your helpful tip here</div>'
                },
                {
                    'name': '⚠️ Warning Box',
                    'description': 'Attention-grabbing warning or caution message',
                    'content': '<div style="background:#fef3c7;border-left:4px solid #f59e0b;padding:12px;border-radius:6px;margin:8px 0;">⚠️ <strong>Warning:</strong> Important notice here</div>'
                },
                {
                    'name': '✅ Success Box',
                    'description': 'Positive feedback or success message box',
                    'content': '<div style="background:#dcfce7;border-left:4px solid #22c55e;padding:12px;border-radius:6px;margin:8px 0;">✅ <strong>Success:</strong> Great job! Task completed.</div>'
                },
                {
                    'name': '📋 Checklist',
                    'description': 'Interactive checklist for tasks and to-do items',
                    'content': '<h3>📋 Checklist</h3><ul class="wysiwyg-checklist"><li>Task 1</li><li>Task 2</li><li>Task 3</li></ul>'
                },
                {
                    'name': '📊 Simple Table',
                    'description': 'Basic table structure for data presentation',
                    'content': '<table class="wysiwyg-table-advanced"><thead><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr></thead><tbody><tr><td>Data 1</td><td>Data 2</td><td>Data 3</td></tr></tbody></table>'
                }
            ],
            
            # Collaboration settings (disabled by default)
            'collaboration': {
                'enabled': False,
                'userId': None,
                'userName': None
            }
        }
        
        # Merge with custom config if provided
        if config:
            self.v2_config.update(config)
    
    def get_context(self, name, value, attrs):
        """Get context for rendering the widget template."""
        context = super().get_context(name, value, attrs)
        
        # Get final attributes
        final_attrs = self.build_attrs(attrs, {'name': name})
        
        # Add v2-specific data attributes
        final_attrs['data-wysiwyg-v2'] = ''
        final_attrs['data-wysiwyg-height'] = self.v2_config.get('height', 400)
        final_attrs['data-wysiwyg-max-height'] = self.v2_config.get('maxHeight', 750)
        final_attrs['data-wysiwyg-placeholder'] = self.v2_config.get('placeholder', 'Start typing...')
        
        # Add CSS classes
        css_classes = final_attrs.get('class', '').split()
        css_classes.extend(['kria-editor-v2', 'form-control'])
        final_attrs['class'] = ' '.join(css_classes)
        
        context.update({
            'widget': {
                'name': name,
                'value': value or '',
                'attrs': final_attrs,
                'config': self.v2_config,
                'config_json': mark_safe(json.dumps(self.v2_config, indent=2))
            }
        })
        
        return context
    
    def render(self, name, value, attrs=None, renderer=None):
        """Render the v2 editor widget."""
        context = self.get_context(name, value, attrs)
        
        if renderer is None:
            renderer = get_default_renderer()
        
        return renderer.render(self.template_name, context)


class KriaEditorV2AdminWidget(KriaEditorV2Widget):
    """
    Admin-optimized version of the v2 editor widget.
    
    Provides a streamlined interface for Django admin with:
    - Compact toolbar configuration
    - Admin-friendly styling
    - Optimized for content management
    """
    
    def __init__(self, attrs=None, config=None):
        # Admin-specific configuration
        admin_config = {
            'height': 350,
            'maxHeight': 600,
            'toolbar': [
                'undo', 'redo', '|',
                'bold', 'italic', 'underline', 'highlight', '|',
                'h1', 'h2', 'h3', 'p', '|',
                'ul', 'ol', 'checklist', '|',
                'link', 'image', 'video', 'table', '|',
                'quote', 'code', 'collapsible', '|',
                'findReplace', 'templates', 'fullscreen'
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
        
        # Merge with custom config
        if config:
            admin_config.update(config)
        
        super().__init__(attrs, admin_config)


class KriaEditorV2MinimalWidget(KriaEditorV2Widget):
    """
    Minimal version of the v2 editor widget.
    
    Provides essential features only:
    - Basic formatting tools
    - Limited toolbar
    - Optimized for simple content editing
    """
    
    def __init__(self, attrs=None, config=None):
        # Minimal configuration
        minimal_config = {
            'height': 250,
            'maxHeight': 400,
            'toolbar': [
                'bold', 'italic', 'underline', 'highlight', '|',
                'h2', 'h3', 'p', '|',
                'ul', 'ol', '|',
                'link', 'image', '|',
                'removeFormat'
            ],
            'features': {
                'dragDrop': True,
                'imageResize': False,
                'tableAdvanced': False,
                'wordCount': False,
                'findReplace': False,
                'templates': False,
                'snippets': False
            },
            'templates': [],
            'snippets': []
        }
        
        # Merge with custom config
        if config:
            minimal_config.update(config)
        
        super().__init__(attrs, minimal_config)


class KriaEditorV2CollaborativeWidget(KriaEditorV2Widget):
    """
    Collaborative version of the v2 editor widget.
    
    Enhanced for team collaboration with:
    - Real-time collaboration features
    - Comments and mentions
    - User tracking
    - Advanced templates for team workflows
    """
    
    def __init__(self, attrs=None, config=None, user_id=None, user_name=None):
        # Collaborative configuration
        collab_config = {
            'height': 450,
            'maxHeight': 800,
            'collaboration': {
                'enabled': True,
                'userId': user_id,
                'userName': user_name
            },
            'features': {
                'dragDrop': True,
                'imageResize': True,
                'tableAdvanced': True,
                'wordCount': True,
                'findReplace': True,
                'templates': True,
                'snippets': True,
                'collaboration': True
            },
            # Enhanced templates for collaboration
            'templates': [
                {
                    'name': 'Team Meeting Notes',
                    'description': 'Collaborative meeting template with participant tracking',
                    'content': '<h2>🤝 Team Meeting Notes</h2><p><strong>Date:</strong> </p><p><strong>Facilitator:</strong> </p><p><strong>Participants:</strong></p><ul class="wysiwyg-checklist"><li>Participant 1</li><li>Participant 2</li></ul><h3>Discussion Points</h3><div class="wysiwyg-collapsible"><div class="wysiwyg-collapsible-header">Topic 1</div><div class="wysiwyg-collapsible-content"><p>Discussion notes...</p></div></div><h3>Action Items</h3><ul class="wysiwyg-checklist"><li>Action item with @assignee</li></ul>'
                },
                {
                    'name': 'Project Status Report',
                    'description': 'Weekly project status template for team updates',
                    'content': '<h2>📊 Project Status Report</h2><p><strong>Week of:</strong> </p><p><strong>Project:</strong> </p><h3>✅ Completed This Week</h3><ul class="wysiwyg-checklist"><li class="checked">Completed task 1</li><li class="checked">Completed task 2</li></ul><h3>🚧 In Progress</h3><ul class="wysiwyg-checklist"><li>Ongoing task 1</li><li>Ongoing task 2</li></ul><h3>📋 Next Week</h3><ul class="wysiwyg-checklist"><li>Planned task 1</li><li>Planned task 2</li></ul><h3>🚨 Blockers & Issues</h3><p>Any blockers or issues...</p>'
                },
                {
                    'name': 'Decision Document',
                    'description': 'Template for documenting team decisions and rationale',
                    'content': '<h2>📋 Decision Document</h2><p><strong>Decision:</strong> </p><p><strong>Date:</strong> </p><p><strong>Decision Makers:</strong> </p><h3>Background</h3><p>Context and background information...</p><h3>Options Considered</h3><table class="wysiwyg-table-advanced"><thead><tr><th>Option</th><th>Pros</th><th>Cons</th><th>Impact</th></tr></thead><tbody><tr><td>Option 1</td><td>Benefits...</td><td>Drawbacks...</td><td>Impact...</td></tr></tbody></table><h3>Decision & Rationale</h3><p>Final decision and reasoning...</p><h3>Action Items</h3><ul class="wysiwyg-checklist"><li>Follow-up task 1</li><li>Follow-up task 2</li></ul>'
                }
            ]
        }
        
        # Merge with custom config
        if config:
            collab_config.update(config)
        
        super().__init__(attrs, collab_config)