#!/usr/bin/env python

import os
from setuptools import setup, find_packages

with open(os.path.join(os.path.dirname(__file__), 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='django-kria-editor',
    version='1.0.0',
    description='Django integration for Kria Lite WYSIWYG Editor - A lightweight, dependency-free rich text editor',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Kria Editor Team',
    author_email='support@krialite.com',
    url='https://github.com/vinaysikarwar/django-kria-editor',
    license='MIT',
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    python_requires='>=3.8',
    install_requires=[
        'Django>=3.2',
        'Pillow>=8.0.0',
    ],
    extras_require={
        'dev': [
            'pytest>=6.0',
            'pytest-django>=4.0',
            'pytest-cov>=2.10',
            'black>=21.0',
            'flake8>=3.8',
            'isort>=5.0',
        ],
        's3': [
            'django-storages>=1.12',
            'boto3>=1.20',
        ],
        'azure': [
            'django-storages>=1.12',
            'azure-storage-blob>=12.0',
        ],
        'gcs': [
            'django-storages>=1.12',
            'google-cloud-storage>=2.0',
        ],
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Environment :: Web Environment',
        'Framework :: Django',
        'Framework :: Django :: 3.2',
        'Framework :: Django :: 4.0',
        'Framework :: Django :: 4.1',
        'Framework :: Django :: 4.2',
        'Framework :: Django :: 5.0',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Internet :: WWW/HTTP',
        'Topic :: Internet :: WWW/HTTP :: Dynamic Content',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Text Editors',
        'Topic :: Text Editors :: Text Processing',
    ],
    keywords='django wysiwyg editor rich-text kria-editor vanilla-js lightweight',
    project_urls={
        'Documentation': 'https://github.com/vinaysikarwar/django-kria-editor#readme',
        'Source': 'https://github.com/vinaysikarwar/django-kria-editor',
        'Tracker': 'https://github.com/vinaysikarwar/django-kria-editor/issues',
        'Demo': 'https://vinaysikarwar.github.io/kria-lite/',
    },
)