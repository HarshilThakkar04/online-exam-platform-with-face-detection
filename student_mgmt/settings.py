from pathlib import Path
import os  # 👈 needed for BASE_DIR handling

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-3rpwoa7w91l1fwd3_#396606w@*%_69$d$n5wc+zh0x(r*mu36'

DEBUG = True

ALLOWED_HOSTS = []

# ✅ Register your Django app here
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'studentapp',  # 👈 Add your app here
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

ROOT_URLCONF = 'student_mgmt.urls'

# ✅ Enable custom templates folder (if needed)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],  # 👈 optional if using global templates
        'APP_DIRS': True,  # 👈 Looks inside each app’s templates folder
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

WSGI_APPLICATION = 'student_mgmt.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'students',          # ✅ Replace with your MySQL database name
        'USER': 'root',       # ✅ Replace with your MySQL username (e.g., root)
        'PASSWORD': 'Harshil',  # ✅ Replace with your MySQL password
        'HOST': 'localhost',             # or use '127.0.0.1'
        'PORT': '3306',                  # Default MySQL port
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"
        }
    }
}

# Remove all password validators to allow any password
AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

# ✅ Static files (CSS, JS, etc.)
STATIC_URL = 'static/'

GEMINI_API_KEY = 'AIzaSyAHNvqedAPfMD9LpyKjygRugTMl6R461n8'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'