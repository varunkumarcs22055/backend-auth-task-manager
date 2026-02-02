"""
Development settings for PrimeTrade project.
"""
from .base import *

DEBUG = True

# Allow all hosts in development
ALLOWED_HOSTS = ['*']

# Add browsable API renderer in development
REST_FRAMEWORK['DEFAULT_RENDERER_CLASSES'] = (
    'rest_framework.renderers.JSONRenderer',
    'rest_framework.renderers.BrowsableAPIRenderer',
)

# CORS - Allow all origins in development
CORS_ALLOW_ALL_ORIGINS = True

# Disable password validators in development for easier testing
AUTH_PASSWORD_VALIDATORS = []

# Console email backend for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
