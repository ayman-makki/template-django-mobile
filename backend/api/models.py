from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

from core.storage_backends import get_private_file_storage


class User(AbstractUser):
    """Custom user model with Firebase authentication support."""

    class Role(models.TextChoices):
        ADMIN = "admin", _("Administrator")
        USER = "user", _("User")
        STAFF = "staff", _("Staff")

    class Status(models.TextChoices):
        PENDING = "pending", _("Pending")
        VALIDATED = "validated", _("Validated")
        SUSPENDED = "suspended", _("Suspended")

    firebase_uid = models.CharField(
        max_length=128,
        unique=True,
        null=True,
        blank=True,
        verbose_name=_("Firebase UID"),
        help_text=_("Unique identifier from Firebase Authentication"),
    )
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        default="",
        verbose_name=_("phone number"),
        help_text=_("User's phone number"),
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.USER,
        verbose_name=_("role"),
        help_text=_("User's role in the application"),
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name=_("status"),
        help_text=_("User account validation status"),
    )
    preferred_language = models.CharField(
        max_length=10,
        blank=True,
        verbose_name=_("preferred language"),
        help_text=_("User's preferred language code (e.g., en, fr)"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("created at"),
        help_text=_("Account creation date and time"),
    )
    modified_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_("modified at"),
        help_text=_("Last modification date and time"),
    )

    class Meta:
        db_table = "users"
        verbose_name = _("user")
        verbose_name_plural = _("users")

    def __str__(self):
        return self.email if self.email else self.username


class Profile(models.Model):
    """Extended user profile with additional information."""

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name=_("user"),
        help_text=_("User associated with this profile"),
    )
    address = models.TextField(
        blank=True,
        verbose_name=_("address"),
        help_text=_("Full postal address"),
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=_("city"),
        help_text=_("City of residence"),
    )
    country = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=_("country"),
        help_text=_("Country of residence"),
    )
    postal_code = models.CharField(
        max_length=20,
        blank=True,
        verbose_name=_("postal code"),
        help_text=_("Postal/ZIP code"),
    )
    photo = models.ImageField(
        upload_to="profiles/photos/",
        storage=get_private_file_storage,
        blank=True,
        verbose_name=_("photo"),
        help_text=_("Profile photo (optional)"),
    )
    bio = models.TextField(
        blank=True,
        verbose_name=_("bio"),
        help_text=_("Short biography or description"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("created at"),
        help_text=_("Profile creation date and time"),
    )
    modified_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_("modified at"),
        help_text=_("Last modification date and time"),
    )

    class Meta:
        db_table = "profiles"
        verbose_name = _("profile")
        verbose_name_plural = _("profiles")

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.city}, {self.country}" if self.city else self.user.get_full_name()
