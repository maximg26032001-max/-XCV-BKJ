import os
from pathlib import Path

# Базовая директория проекта
BASE_DIR = Path(__file__).resolve().parent.parent


# ==================== БЕЗОПАСНОСТЬ ====================

SECRET_KEY = 'django-insecure-buf$7)+y0-$+$8zm+rz7k^tv$q192&_69i&-b*q(fohgw-5g-n'

DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']




# ==================== ПРИЛОЖЕНИЯ ====================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # наши приложения
    'users',
    'blog',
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

ROOT_URLCONF = 'config.urls'


# ==================== ШАБЛОНЫ ====================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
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

WSGI_APPLICATION = 'config.wsgi.application'


# ==================== БАЗА ДАННЫХ ====================

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ==================== ВАЛИДАЦИЯ ПАРОЛЕЙ ====================

# Упрощённая валидация (для дипломного проекта — чтобы легко тестировать)
AUTH_PASSWORD_VALIDATORS = []


# ==================== ЛОКАЛИЗАЦИЯ ====================

LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Europe/Moscow'
USE_I18N = True
USE_TZ = True


# ==================== СТАТИКА ====================

STATIC_URL = 'static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')


# ==================== МЕДИА ====================

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


# ==================== АВТОРИЗАЦИЯ ====================

LOGIN_URL = 'users:login'
LOGIN_REDIRECT_URL = 'blog:post_list'
LOGOUT_REDIRECT_URL = 'blog:post_list'


# ==================== EMAIL ====================

# Письма выводятся в консоль (терминал) — удобно для разработки
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Для реальной отправки через Gmail (когда понадобится):
# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# EMAIL_HOST = 'smtp.gmail.com'
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = 'твой@gmail.com'
# EMAIL_HOST_PASSWORD = 'пароль-приложения'


# ==================== ПРОЧЕЕ ====================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'