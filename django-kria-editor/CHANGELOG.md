# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-09-27

### Added
- Initial release of Django Kria Editor
- Integration with Kria Lite WYSIWYG Editor
- Support for Basic, Advanced, and Enterprise editor versions
- Django form fields and widgets
- Template tags for easy integration
- Image upload functionality with progress tracking
- HTML sanitization with configurable allowed tags
- Django Admin integration
- Cloud storage support (AWS S3, Azure, Google Cloud)
- Thumbnail generation for uploaded images
- Word count and reading time utilities
- Comprehensive test suite
- Example Django project
- Full documentation and API reference

### Features
- **Zero JavaScript Dependencies**: Built with vanilla JS
- **Lightweight**: Only ~3-6KB minified + gzipped  
- **Multiple Editor Versions**: Basic, Advanced, Enterprise
- **Django Integration**: Seamless form and model integration
- **Cloud Storage**: Support for major cloud providers
- **Admin Support**: Works with Django Admin out of the box
- **Customizable**: Extensive configuration options
- **Mobile Friendly**: Responsive design with touch support
- **Secure**: HTML sanitization and upload validation

### Security
- HTML content sanitization with bleach
- File upload validation and size limits
- CSRF protection for upload endpoints
- Configurable allowed file extensions
- Safe filename generation

### Performance
- Minified JavaScript assets
- Thumbnail generation for images
- Efficient static file handling
- Lazy loading of editor assets

### Compatibility
- Django 3.2+
- Python 3.8+
- All modern browsers
- Mobile and tablet devices

## [Unreleased]

### Planned
- Real-time collaboration features (Enterprise)
- Advanced comment system
- Version history and change tracking  
- Plugin system for custom extensions
- Integration with popular CMS systems
- Enhanced accessibility features
- More cloud storage backends
- Advanced image editing tools