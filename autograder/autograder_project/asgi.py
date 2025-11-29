"""
ASGI config for autograder_project project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'autograder_project.settings')

application = get_asgi_application()
