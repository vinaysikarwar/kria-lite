"""
Tests for Django Kria Editor widgets.
"""

from django.test import TestCase
from django.forms import Form

from django_kria_editor.widgets import KriaEditorWidget, KriaEditorAdminWidget
from django_kria_editor.fields import KriaEditorField


class TestKriaEditorWidget(TestCase):
    """Test KriaEditorWidget functionality."""
    
    def setUp(self):
        self.widget = KriaEditorWidget()
    
    def test_widget_initialization(self):
        """Test widget can be initialized."""
        self.assertIsInstance(self.widget, KriaEditorWidget)
    
    def test_widget_with_config(self):
        """Test widget with custom configuration."""
        config = {'height': 500, 'toolbar': 'minimal'}
        widget = KriaEditorWidget(config=config)
        self.assertEqual(widget.config, config)
    
    def test_format_value(self):
        """Test value formatting."""
        # Test string value
        self.assertEqual(self.widget.format_value('test content'), 'test content')
        
        # Test None value
        self.assertEqual(self.widget.format_value(None), '')
        
        # Test dict value (JSON field)
        dict_value = {'content': 'test content', 'metadata': {}}
        self.assertEqual(self.widget.format_value(dict_value), 'test content')


class TestKriaEditorAdminWidget(TestCase):
    """Test KriaEditorAdminWidget functionality."""
    
    def test_admin_widget_initialization(self):
        """Test admin widget can be initialized."""
        widget = KriaEditorAdminWidget()
        self.assertIsInstance(widget, KriaEditorAdminWidget)
    
    def test_admin_widget_media(self):
        """Test admin widget includes correct media files."""
        widget = KriaEditorAdminWidget()
        self.assertIn('admin.css', str(widget.media))


class TestKriaEditorField(TestCase):
    """Test KriaEditorField functionality."""
    
    def test_field_initialization(self):
        """Test field can be initialized."""
        field = KriaEditorField()
        self.assertIsInstance(field, KriaEditorField)
    
    def test_field_with_config(self):
        """Test field with custom configuration."""
        config = {'height': 300}
        field = KriaEditorField(config=config)
        self.assertEqual(field.config, config)
    
    def test_formfield(self):
        """Test form field generation."""
        field = KriaEditorField()
        form_field = field.formfield()
        self.assertIsInstance(form_field.widget, KriaEditorWidget)


class TestForm(Form):
    """Test form with KriaEditorField."""
    content = KriaEditorField()


class TestFormIntegration(TestCase):
    """Test form integration."""
    
    def test_form_with_kria_field(self):
        """Test form containing KriaEditorField."""
        form = TestForm()
        self.assertIn('content', form.fields)
        self.assertIsInstance(form.fields['content'].widget, KriaEditorWidget)