#media_app/storage_backends.py
# docs : https://community.hetzner.com/tutorials/object-storage-django-storages

from django.conf import settings
from django.core.files.storage import FileSystemStorage
from storages.backends.s3boto3 import S3Boto3Storage

settings.LOCATION_PREFIX

class BaseMediaStorage(S3Boto3Storage):
    signature_version = "s3"
    file_overwrite = False
    custom_domain = False


class PublicMediaStorage(BaseMediaStorage):
    location = settings.PUBLIC_MEDIA_LOCATION
    default_acl = "public-read"


class PrivateMediaStorage(S3Boto3Storage):
    location = settings.PRIVATE_MEDIA_LOCATION
    default_acl = "private"


class PrivateFileSystemStorage(FileSystemStorage):
    """
    Custom FileSystemStorage for private files in development.
    Stores files in media/private/ and generates URLs with /media/private/ prefix.
    """
    def __init__(self):
        super().__init__(
            location=settings.MEDIA_ROOT / "private",
            base_url="/media/private/"
        )


def get_private_file_storage():
    """
    Returns the appropriate storage backend for private files.
    Uses PrivateFileSystemStorage in development and PrivateMediaStorage (S3) in production.
    """
    if not settings.USE_S3_STORAGE:
        return PrivateFileSystemStorage()
    else:
        return PrivateMediaStorage()
