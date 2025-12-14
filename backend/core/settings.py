import logging
from os import environ
from pathlib import Path

import firebase_admin
from django.core.management.utils import get_random_secret_key
from django.templatetags.static import static
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _

logger = logging.getLogger(__name__)

######################################################################
# General
######################################################################
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = environ.get("SECRET_KEY", get_random_secret_key())

DEBUG = environ.get("DEBUG", "") == "1"

# Allowed hosts from environment variable (comma-separated)
ALLOWED_HOSTS = [
    host.strip()
    for host in environ.get("ALLOWED_HOSTS", "localhost,api").split(",")
    if host.strip()
]

# CSRF trusted origins from environment variable (comma-separated)
CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in environ.get("CSRF_TRUSTED_ORIGINS", "").split(",")
    if origin.strip()
]

WSGI_APPLICATION = "core.wsgi.application"

ROOT_URLCONF = "core.urls"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

######################################################################
# Apps
######################################################################
INSTALLED_APPS = [
    "unfold",
    "unfold.contrib.filters",  # optional, if special filters are needed
    "unfold.contrib.forms",  # optional, if special form elements are needed
    "unfold.contrib.inlines",  # optional, if special inlines are needed
    "unfold.contrib.import_export",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    'whitenoise.runserver_nostatic',  # whitenoise runserver
    "rest_framework",
    "drf_spectacular",
    "import_export",
    "storages",
    "core",
    "api",
    "emails",
    "notifications",
]

######################################################################
# Middleware
######################################################################
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    'whitenoise.middleware.WhiteNoiseMiddleware',  # whitenoise middleware
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

######################################################################
# Templates
######################################################################
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [
            BASE_DIR / "api" / "templates",
        ],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

######################################################################
# Database
######################################################################
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "USER": environ.get("DATABASE_USER", "postgres"),
        "PASSWORD": environ.get("DATABASE_PASSWORD", "change-password"),
        "NAME": environ.get("DATABASE_NAME", "db"),
        "HOST": environ.get("DATABASE_HOST", "db"),
        "PORT": environ.get("DATABASE_PORT", "5432"),
        "TEST": {
            "NAME": "test",
        },
        # Persistent database connections for production
        "CONN_MAX_AGE": int(environ.get("DATABASE_CONN_MAX_AGE", "0")),
    }
}

######################################################################
# Authentication
######################################################################
AUTH_USER_MODEL = "api.User"

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

######################################################################
# Internationalization
######################################################################
LANGUAGE_CODE = "en"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True

LANGUAGES = (
    ("en", _("English")),
    ("fr", _("French")),
)

######################################################################
# Static and Media Files
######################################################################
STATIC_URL = environ.get("STATIC_URL", "static/")
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = environ.get("MEDIA_URL", "media/")
MEDIA_ROOT = BASE_DIR / "media"

######################################################################
# Storage Configuration (S3 for Hetzner Object Storage)
######################################################################
# Storage backends
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage" if DEBUG else "whitenoise.storage.CompressedStaticFilesStorage",
    }
}

LOCATION_PREFIX = environ.get("AWS_S3_ROOT_FOLDER", "")
PUBLIC_MEDIA_LOCATION = f"{LOCATION_PREFIX}media"
PRIVATE_MEDIA_LOCATION = f"{LOCATION_PREFIX}private"

USE_S3_STORAGE = environ.get("USE_S3_STORAGE", "") == "1"

if USE_S3_STORAGE:
    # S3 Configuration for Hetzner Object Storage
    AWS_S3_ENDPOINT_URL = environ.get("AWS_S3_ENDPOINT_URL")
    AWS_ACCESS_KEY_ID = environ.get("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = environ.get("AWS_SECRET_ACCESS_KEY")
    AWS_STORAGE_BUCKET_NAME = environ.get("AWS_STORAGE_BUCKET_NAME")
    AWS_S3_REGION_NAME = environ.get("AWS_S3_REGION_NAME", "eu-central")
    # Set "virtual" for https://<bucket_name>.<endpoint>.com
    # Set "path" for https://<endpoint>.com/<bucket_name>
    # Hetzner Object Storage uses "virtual".
    AWS_S3_ADDRESSING_STYLE = "virtual"

    # S3 root folder for environment separation (e.g., "staging" or "production")
    # This allows using the same bucket for different environments
    AWS_S3_ROOT_FOLDER = environ.get("AWS_S3_ROOT_FOLDER", "")

    # S3 settings
    AWS_S3_FILE_OVERWRITE = False
    AWS_DEFAULT_ACL = None

    AWS_QUERYSTRING_AUTH = False  # Public URLs for static files
    PRESIGNED_URL_EXPIRATION = int(environ.get("PRESIGNED_URL_EXPIRATION", 600))
    # Storage backends
    STORAGES["default"] = {
            "BACKEND": "core.storage_backends.PublicMediaStorage",
    }

    if AWS_S3_ENDPOINT_URL and AWS_STORAGE_BUCKET_NAME:
        # Construct URL from endpoint
        MEDIA_URL = f"{AWS_S3_ENDPOINT_URL}/{AWS_STORAGE_BUCKET_NAME}/{LOCATION_PREFIX}media/"
        # STATIC_URL = f"{AWS_S3_ENDPOINT_URL}/{AWS_STORAGE_BUCKET_NAME}/{LOCATION_PREFIX}static/"
else:
    # Default local storage
    STORAGES = {
        "default": {
            "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    }

######################################################################
# Security Settings (Production)
######################################################################
if not DEBUG:
    # HTTPS settings
    SECURE_SSL_REDIRECT = environ.get("SECURE_SSL_REDIRECT", "1") == "1"
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

    # HSTS settings
    SECURE_HSTS_SECONDS = int(environ.get("SECURE_HSTS_SECONDS", "31536000"))  # 1 year
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True

    # Cookie security
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    # Additional security headers
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = "DENY"

######################################################################
# Email Configuration
######################################################################
EMAIL_BACKEND = environ.get(
    "EMAIL_BACKEND", "django.core.mail.backends.console.EmailBackend"
)
EMAIL_HOST = environ.get("EMAIL_HOST", "localhost")
EMAIL_PORT = int(environ.get("EMAIL_PORT", "587"))
EMAIL_USE_TLS = environ.get("EMAIL_USE_TLS", "1") == "1"
EMAIL_USE_SSL = environ.get("EMAIL_USE_SSL", "") == "1"
EMAIL_HOST_USER = environ.get("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = environ.get("EMAIL_HOST_PASSWORD", "")
DEFAULT_FROM_EMAIL = environ.get("DEFAULT_FROM_EMAIL", "noreply@example.com")
SERVER_EMAIL = environ.get("SERVER_EMAIL", DEFAULT_FROM_EMAIL)
EMAIL_SUBJECT_PREFIX = environ.get("EMAIL_SUBJECT_PREFIX", "[Django Expo Template] ")

# Environment detection for staging email redirect
ENVIRONMENT = environ.get("ENVIRONMENT", "development")  # development, staging, production
IS_STAGING = ENVIRONMENT == "staging"

# Staging email override - all emails will be sent to this address in staging
STAGING_EMAIL_RECIPIENT = environ.get("STAGING_EMAIL_RECIPIENT", "")

# Base URL for email tracking and links
SITE_BASE_URL = environ.get("SITE_BASE_URL", "http://localhost:8000")

######################################################################
# Cache Configuration (Redis)
######################################################################
REDIS_URL = environ.get("REDIS_URL")

if REDIS_URL:
    CACHES = {
        "default": {
            "BACKEND": "django_redis.cache.RedisCache",
            "LOCATION": REDIS_URL,
            "OPTIONS": {
                "CLIENT_CLASS": "django_redis.client.DefaultClient",
            },
        }
    }
    # Use Redis for sessions for better performance
    SESSION_ENGINE = "django.contrib.sessions.backends.cache"
    SESSION_CACHE_ALIAS = "default"
else:
    # Fallback to local memory cache for development without Redis
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
            "LOCATION": "unique-snowflake",
        }
    }

######################################################################
# Logging
######################################################################
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
        "simple": {
            "format": "{levelname} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "verbose" if not DEBUG else "simple",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": environ.get("LOG_LEVEL", "INFO"),
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": environ.get("DJANGO_LOG_LEVEL", "INFO"),
            "propagate": False,
        },
    },
}

######################################################################
# Firebase Configuration
######################################################################
FIREBASE_CREDENTIALS_PATH = environ.get("FIREBASE_CREDENTIALS_PATH", "")
FIREBASE_ENABLED = False

if FIREBASE_CREDENTIALS_PATH:
    try:
        from firebase_admin import credentials

        cred = credentials.Certificate(FIREBASE_CREDENTIALS_PATH)
        firebase_admin.initialize_app(cred)
        FIREBASE_ENABLED = True
        logger.info("Firebase Admin SDK initialized successfully")
    except Exception as e:
        logger.warning(f"Failed to initialize Firebase Admin SDK: {e}")
        FIREBASE_ENABLED = False
else:
    logger.info("Firebase credentials not configured - Firebase authentication disabled")

######################################################################
# Rest Framework
######################################################################
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 10,
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "api.authentication.FirebaseAuthentication",
        "rest_framework.authentication.SessionAuthentication",  # Keep for Django admin
    ],
}

######################################################################
# Unfold Admin Theme
######################################################################
UNFOLD = {
    "SITE_HEADER": _("Django Expo Template"),
    "SITE_TITLE": _("Django Expo Template"),
    "SITE_SUBHEADER": _("Administration"),
    "SITE_ICON": lambda request: static("icon.svg"),
    "SHOW_LANGUAGES": True,
    "SITE_FAVICONS": [
        {
            "rel": "icon",
            "sizes": "32x32",
            "type": "image/svg+xml",
            "href": lambda request: static("icon.svg"),
        },
    ],
    "SITE_DROPDOWN": [
        {
            "icon": "diamond",
            "title": _("Home"),
            "link": reverse_lazy("admin:index"),
        },
    ],
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": _("Users"),
                "separator": False,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Users"),
                        "icon": "person",
                        "link": reverse_lazy("admin:api_user_changelist"),
                    },
                    {
                        "title": _("Profiles"),
                        "icon": "badge",
                        "link": reverse_lazy("admin:api_profile_changelist"),
                    },
                    {
                        "title": _("Groups"),
                        "icon": "group",
                        "link": reverse_lazy("admin:auth_group_changelist"),
                    },
                ],
            },
            {
                "title": _("Emails"),
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Email Logs"),
                        "icon": "mail",
                        "link": reverse_lazy("admin:emails_emaillog_changelist"),
                    },
                ],
            },
            {
                "title": _("Notifications"),
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Push Tokens"),
                        "icon": "smartphone",
                        "link": reverse_lazy("admin:notifications_pushtoken_changelist"),
                    },
                    {
                        "title": _("Notification Logs"),
                        "icon": "notifications",
                        "link": reverse_lazy("admin:notifications_notificationlog_changelist"),
                    },
                ],
            },
        ],
    },
    "THEME": None,  # Allow theme switcher (light/dark)
}
