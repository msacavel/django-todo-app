SECRET_KEY = 'dev'
DEBUG = True
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.staticfiles',
    'todo',
]

MIDDLEWARE = []

ROOT_URLCONF = 'todo_project.urls'

STATIC_URL = '/static/'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': 'db.sqlite3',
    }
}

# 👇 ADD THIS SO DJANGO CAN FIND TEMPLATES
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # look for app templates automatically
        'APP_DIRS': True,  # THIS is the important part
        'OPTIONS': {},
    },
]
