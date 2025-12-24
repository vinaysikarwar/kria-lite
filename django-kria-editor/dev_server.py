#!/usr/bin/env python
"""
Development server script for Django Kria Editor example project.
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    """Run the example project development server."""
    
    # Colors for output
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    
    print(f"{BLUE}🚀 Django Kria Editor Development Server{ENDC}")
    print(f"{BLUE}=====================================\n{ENDC}")
    
    # Check if we're in the right directory
    if not Path('setup.py').exists():
        print(f"{RED}❌ Error: This script must be run from the django-kria-editor root directory{ENDC}")
        sys.exit(1)
    
    # Change to example project directory
    example_dir = Path('example_project')
    if not example_dir.exists():
        print(f"{RED}❌ Error: example_project directory not found{ENDC}")
        sys.exit(1)
    
    os.chdir(example_dir)
    
    # Check if Django is installed
    try:
        import django
        print(f"{GREEN}✅ Django {django.get_version()} found{ENDC}")
    except ImportError:
        print(f"{RED}❌ Django not found. Please install with: pip install Django{ENDC}")
        sys.exit(1)
    
    # Install the package in development mode
    print(f"{BLUE}📦 Installing django-kria-editor in development mode...{ENDC}")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-e', '..'], 
                      check=True, capture_output=True)
        print(f"{GREEN}✅ Package installed successfully{ENDC}")
    except subprocess.CalledProcessError as e:
        print(f"{RED}❌ Failed to install package: {e}{ENDC}")
        sys.exit(1)
    
    # Run migrations
    print(f"{BLUE}🗄️  Running database migrations...{ENDC}")
    try:
        subprocess.run([sys.executable, 'manage.py', 'migrate'], check=True)
        print(f"{GREEN}✅ Migrations completed{ENDC}")
    except subprocess.CalledProcessError:
        print(f"{RED}❌ Migrations failed{ENDC}")
        sys.exit(1)
    
    # Create superuser if it doesn't exist
    print(f"{BLUE}👤 Creating superuser (if needed)...{ENDC}")
    try:
        from django.core.management import execute_from_command_line
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'example_project.settings')
        
        import django
        django.setup()
        
        from django.contrib.auth.models import User
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin')
            print(f"{GREEN}✅ Superuser created (admin/admin){ENDC}")
        else:
            print(f"{YELLOW}⚠️  Superuser already exists{ENDC}")
    except Exception as e:
        print(f"{YELLOW}⚠️  Could not create superuser: {e}{ENDC}")
    
    # Collect static files
    print(f"{BLUE}📁 Collecting static files...{ENDC}")
    try:
        subprocess.run([sys.executable, 'manage.py', 'collectstatic', '--noinput'], 
                      check=True, capture_output=True)
        print(f"{GREEN}✅ Static files collected{ENDC}")
    except subprocess.CalledProcessError:
        print(f"{YELLOW}⚠️  Static files collection failed (non-critical){ENDC}")
    
    # Start the development server
    print(f"\n{GREEN}🌟 Starting development server...{ENDC}")
    print(f"{BLUE}📍 Admin interface: http://127.0.0.1:8000/admin/{ENDC}")
    print(f"{BLUE}👤 Login: admin / admin{ENDC}")
    print(f"{BLUE}🎯 Editor demo: http://127.0.0.1:8000/{ENDC}")
    print(f"\n{YELLOW}Press Ctrl+C to stop the server{ENDC}\n")
    
    try:
        subprocess.run([sys.executable, 'manage.py', 'runserver'], check=True)
    except KeyboardInterrupt:
        print(f"\n{GREEN}👋 Development server stopped{ENDC}")
    except subprocess.CalledProcessError as e:
        print(f"\n{RED}❌ Server error: {e}{ENDC}")
        sys.exit(1)

if __name__ == '__main__':
    main()