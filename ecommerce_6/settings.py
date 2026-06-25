import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-key'
DEBUG = True
ALLOWED_HOSTS = ['*']

# Permitir orígenes de Codespaces y Local
CSRF_TRUSTED_ORIGINS = ['http://localhost:8000', 'https://*.app.github.dev', 'https://*.githubpreview.dev']

INSTALLED_APPS = [
    'django.contrib.admin', 'django.contrib.auth', 'django.contrib.contenttypes',
    'django.contrib.sessions', 'django.contrib.messages', 'django.contrib.staticfiles',
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ecommerce_6.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'ecommerce_6.wsgi.application'
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': BASE_DIR / 'db.sqlite3'}}
AUTH_PASSWORD_VALIDATORS = []
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'UTC'
STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Permisos expandidos para evitar el bloqueo 403 en entornos de desarrollo
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:8000', 
    'https://localhost:8000', 
    'http://127.0.0.1:8000', 
    'https://*.app.github.dev', 
    'https://*.githubpreview.dev'
]

# Añadimos el puerto 8001 a los orígenes de confianza
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:8000', 
    'https://localhost:8000', 
    'http://localhost:8001', 
    'https://localhost:8001', 
    'https://*.app.github.dev', 
    'https://*.githubpreview.dev'
]

# Ajustes de cookies para evitar el error CSRF en desarrollo
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
CSRF_COOKIE_HTTPONLY = False
