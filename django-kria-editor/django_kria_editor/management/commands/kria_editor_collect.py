"""
Management command to collect and update Kria Editor static files.
"""

from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Collect Kria Editor static files and update JavaScript assets'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--update-js',
            action='store_true',
            help='Update JavaScript files from the original Kria Editor repository',
        )
        parser.add_argument(
            '--version',
            type=str,
            choices=['basic', 'advanced', 'enterprise'],
            help='Specify which version to update',
        )
    
    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Starting Kria Editor static files collection...')
        )
        
        if options['update_js']:
            self.update_javascript_files(options['version'])
        
        # Collect static files
        call_command('collectstatic', '--noinput', verbosity=0)
        
        self.stdout.write(
            self.style.SUCCESS('Successfully collected Kria Editor static files!')
        )
    
    def update_javascript_files(self, version=None):
        """
        Update JavaScript files from the original repository.
        """
        self.stdout.write('Updating JavaScript files...')
        
        # This would typically download/update from the original repo
        # For now, we'll just show a message
        if version:
            self.stdout.write(f'Updating {version} version...')
        else:
            self.stdout.write('Updating all versions...')
        
        self.stdout.write(
            self.style.WARNING(
                'JavaScript file updates should be done manually by copying '
                'from the original Kria Editor repository.'
            )
        )