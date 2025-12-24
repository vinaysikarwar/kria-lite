#!/usr/bin/env bash

# Build and publish script for Django Kria Editor

set -e

echo "🚀 Starting Django Kria Editor build and publish process..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if we're in the right directory
if [ ! -f "setup.py" ] || [ ! -f "pyproject.toml" ]; then
    echo -e "${RED}❌ Error: This script must be run from the django-kria-editor root directory${NC}"
    exit 1
fi

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo -e "${YELLOW}⚠️  Warning: No virtual environment detected. It's recommended to run this in a virtual environment.${NC}"
    read -p "Continue anyway? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Function to check command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check required tools
echo -e "${BLUE}🔍 Checking required tools...${NC}"

if ! command_exists python; then
    echo -e "${RED}❌ Error: Python is not installed${NC}"
    exit 1
fi

if ! command_exists pip; then
    echo -e "${RED}❌ Error: pip is not installed${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Python and pip are available${NC}"

# Install/upgrade build tools
echo -e "${BLUE}📦 Installing/upgrading build tools...${NC}"
pip install --upgrade pip setuptools wheel build twine

# Clean previous builds
echo -e "${BLUE}🧹 Cleaning previous builds...${NC}"
rm -rf build/
rm -rf dist/
rm -rf *.egg-info/
find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
find . -name "*.pyc" -delete 2>/dev/null || true

# Run tests
echo -e "${BLUE}🧪 Running tests...${NC}"
if command_exists pytest; then
    python -m pytest tests/ -v
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Tests failed. Aborting build.${NC}"
        exit 1
    fi
    echo -e "${GREEN}✅ All tests passed${NC}"
else
    echo -e "${YELLOW}⚠️  pytest not found, skipping tests${NC}"
fi

# Lint code (if available)
if command_exists flake8; then
    echo -e "${BLUE}🔍 Running linting...${NC}"
    flake8 django_kria_editor --max-line-length=88 --extend-ignore=E203,W503
    echo -e "${GREEN}✅ Linting passed${NC}"
fi

# Format code (if available)
if command_exists black; then
    echo -e "${BLUE}🎨 Checking code formatting...${NC}"
    black --check django_kria_editor tests
    echo -e "${GREEN}✅ Code formatting is correct${NC}"
fi

# Build the package
echo -e "${BLUE}🏗️  Building package...${NC}"
python -m build

if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Build failed${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Package built successfully${NC}"

# Check the built package
echo -e "${BLUE}🔍 Checking built package...${NC}"
python -m twine check dist/*

if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Package check failed${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Package check passed${NC}"

# Show what was built
echo -e "${BLUE}📦 Built packages:${NC}"
ls -la dist/

# Ask for publishing confirmation
echo
echo -e "${YELLOW}🚀 Ready to publish to PyPI!${NC}"
echo -e "${YELLOW}This will upload the package to the Python Package Index.${NC}"
echo
read -p "Do you want to publish to PyPI now? (y/N): " -n 1 -r
echo

if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Check if we have PyPI credentials
    if [ ! -f "$HOME/.pypirc" ] && [ -z "$TWINE_USERNAME" ] && [ -z "$TWINE_PASSWORD" ]; then
        echo -e "${RED}❌ No PyPI credentials found.${NC}"
        echo "Please either:"
        echo "1. Create ~/.pypirc with your credentials"
        echo "2. Set TWINE_USERNAME and TWINE_PASSWORD environment variables"
        echo "3. Use: python -m twine upload dist/*"
        exit 1
    fi
    
    echo -e "${BLUE}📤 Uploading to PyPI...${NC}"
    python -m twine upload dist/*
    
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}🎉 Successfully published to PyPI!${NC}"
        echo
        echo "Your package is now available at:"
        echo "https://pypi.org/project/django-kria-editor/"
        echo
        echo "Users can install it with:"
        echo "pip install django-kria-editor"
    else
        echo -e "${RED}❌ Failed to upload to PyPI${NC}"
        exit 1
    fi
else
    echo -e "${BLUE}📦 Package is ready for manual upload:${NC}"
    echo "Run: python -m twine upload dist/*"
fi

echo
echo -e "${GREEN}🎉 Build process completed successfully!${NC}"