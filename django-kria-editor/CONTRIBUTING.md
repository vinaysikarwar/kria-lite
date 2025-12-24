# Contributing to Django Kria Editor

We welcome contributions to Django Kria Editor! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Django 3.2+
- Git
- Virtual environment tool (venv, virtualenv, pipenv, etc.)

### Development Setup

1. **Fork the repository**
   ```bash
   git clone https://github.com/your-username/django-kria-editor.git
   cd django-kria-editor
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Run tests**
   ```bash
   python -m pytest
   ```

5. **Start the example project**
   ```bash
   cd example_project
   python manage.py migrate
   python manage.py runserver
   ```

## 📝 Development Guidelines

### Code Style

We use several tools to maintain code quality:

- **Black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **pytest** for testing

Run all checks:
```bash
# Format code
black django_kria_editor tests

# Sort imports
isort django_kria_editor tests

# Check linting
flake8 django_kria_editor tests

# Run tests
pytest
```

### Commit Messages

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `style:` Code style changes (formatting, etc.)
- `refactor:` Code refactoring
- `test:` Test additions or modifications
- `chore:` Maintenance tasks

Examples:
```
feat: add support for custom toolbar configurations
fix: resolve image upload error with large files
docs: update installation instructions
test: add tests for widget configuration
```

### Branch Naming

Use descriptive branch names:
- `feature/add-custom-toolbar`
- `fix/image-upload-error`
- `docs/update-readme`
- `refactor/widget-code`

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_widgets.py

# Run with coverage
python -m pytest --cov=django_kria_editor

# Run tests for specific Django version
tox -e py39-django32
```

### Writing Tests

- Write tests for all new features
- Maintain or improve test coverage
- Use descriptive test names
- Follow the existing test structure

Example test:
```python
class TestKriaEditorWidget(TestCase):
    def test_widget_renders_correctly(self):
        """Test that widget renders with correct HTML structure."""
        widget = KriaEditorWidget()
        html = widget.render('content', 'test value')
        self.assertIn('kria-editor-textarea', html)
```

## 📚 Documentation

### Updating Documentation

- Update the README.md for user-facing changes
- Add docstrings to new functions and classes
- Update the CHANGELOG.md for all changes
- Include examples for new features

### Documentation Style

- Use clear, concise language
- Include code examples
- Use proper Markdown formatting
- Test all code examples

## 🐛 Reporting Issues

### Bug Reports

When reporting bugs, include:

1. **Environment details**
   - Python version
   - Django version
   - Browser (if applicable)
   - Operating system

2. **Steps to reproduce**
   - Minimal code example
   - Expected behavior
   - Actual behavior

3. **Additional context**
   - Error messages
   - Screenshots (if applicable)
   - Relevant configuration

### Feature Requests

For feature requests, include:

1. **Use case description**
2. **Proposed solution**
3. **Alternative solutions considered**
4. **Additional context**

## 🔧 Pull Request Process

### Before Submitting

1. **Create an issue** (for significant changes)
2. **Fork the repository**
3. **Create a feature branch**
4. **Make your changes**
5. **Add tests** for new functionality
6. **Update documentation**
7. **Run all checks** (tests, linting, formatting)

### Pull Request Guidelines

1. **Fill out the PR template**
2. **Link to related issues**
3. **Keep changes focused** (one feature/fix per PR)
4. **Write clear descriptions**
5. **Include screenshots** (for UI changes)

### Review Process

1. All PRs require review from maintainers
2. Address review feedback promptly
3. Keep PR updated with main branch
4. Squash commits before merging (if requested)

## 🏗️ Project Structure

```
django-kria-editor/
├── django_kria_editor/          # Main package
│   ├── static/                  # Static files (JS, CSS)
│   ├── templates/               # Django templates
│   ├── templatetags/            # Template tags
│   ├── management/              # Management commands
│   ├── migrations/              # Database migrations
│   ├── admin.py                 # Admin integration
│   ├── apps.py                  # App configuration
│   ├── conf.py                  # Configuration
│   ├── fields.py                # Model fields
│   ├── models.py                # Django models
│   ├── urls.py                  # URL patterns
│   ├── utils.py                 # Utility functions
│   ├── views.py                 # Django views
│   └── widgets.py               # Form widgets
├── tests/                       # Test suite
├── example_project/             # Example Django project
├── docs/                        # Documentation
├── README.md                    # Main documentation
├── CHANGELOG.md                 # Change log
├── CONTRIBUTING.md              # This file
├── LICENSE                      # License file
├── setup.py                     # Package setup
└── pyproject.toml              # Build configuration
```

## 🌟 Areas for Contribution

We especially welcome contributions in these areas:

### High Priority
- Bug fixes and stability improvements
- Performance optimizations
- Cross-browser compatibility
- Accessibility enhancements
- Mobile experience improvements

### Medium Priority
- New editor features
- Additional cloud storage backends
- Enhanced admin integration
- Internationalization (i18n)
- Better error handling

### Low Priority
- Code refactoring
- Documentation improvements
- Example applications
- Integration with other Django packages

## 💬 Communication

### Getting Help

- **GitHub Issues**: For bugs and feature requests
- **GitHub Discussions**: For questions and general discussion
- **Email**: For sensitive issues (security, etc.)

### Community Guidelines

- Be respectful and inclusive
- Follow the code of conduct
- Help newcomers get started
- Share knowledge and experience
- Provide constructive feedback

## 🎉 Recognition

Contributors will be:

- Listed in the README.md
- Mentioned in release notes
- Credited in the AUTHORS file
- Invited to join the maintainer team (for significant contributions)

## 📄 Legal

By contributing to Django Kria Editor, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Django Kria Editor! 🙏