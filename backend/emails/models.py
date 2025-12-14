import uuid

from django.conf import settings
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.utils.translation import gettext_lazy as _


class EmailLog(models.Model):
    """Model to track all sent emails with their status and content."""

    class Status(models.TextChoices):
        PENDING = "pending", _("Pending")
        SENT = "sent", _("Sent")
        FAILED = "failed", _("Failed")

    class TemplateType(models.TextChoices):
        GENERIC = "generic", _("Generic")
        WELCOME = "welcome", _("Welcome")
        PASSWORD_RESET = "password_reset", _("Password Reset")
        ACCOUNT_VALIDATION = "account_validation", _("Account Validation")

    # Tracking ID for open tracking
    tracking_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        verbose_name=_("tracking ID"),
        help_text=_("Unique identifier for open tracking"),
    )

    # Recipient information
    recipient_email = models.EmailField(
        verbose_name=_("recipient email"),
        help_text=_("Recipient's email address"),
    )
    recipient_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="email_logs",
        verbose_name=_("recipient user"),
        help_text=_("Associated user (if applicable)"),
    )

    # Email content
    subject = models.CharField(
        max_length=255,
        verbose_name=_("subject"),
        help_text=_("Email subject"),
    )
    template_name = models.CharField(
        max_length=100,
        choices=TemplateType.choices,
        default=TemplateType.GENERIC,
        verbose_name=_("template"),
        help_text=_("Template name used"),
    )
    context_data = models.JSONField(
        default=dict,
        verbose_name=_("context data"),
        help_text=_("JSON data used for template rendering"),
    )
    html_content = models.TextField(
        verbose_name=_("HTML content"),
        help_text=_("Rendered HTML content of the email"),
    )
    text_content = models.TextField(
        blank=True,
        verbose_name=_("text content"),
        help_text=_("Plain text content of the email"),
    )

    # Related object (Generic Foreign Key for linking to any model)
    content_type = models.ForeignKey(
        ContentType,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("content type"),
        help_text=_("Type of related object"),
    )
    object_id = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("object ID"),
        help_text=_("ID of related object"),
    )
    related_object = GenericForeignKey("content_type", "object_id")

    # Status
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name=_("status"),
        help_text=_("Email send status"),
    )
    error_message = models.TextField(
        blank=True,
        verbose_name=_("error message"),
        help_text=_("Error message if failed"),
    )

    # Open tracking
    opened_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("first opened"),
        help_text=_("Date and time of first open"),
    )
    open_count = models.PositiveIntegerField(
        default=0,
        verbose_name=_("open count"),
        help_text=_("Total number of opens"),
    )

    # Staging indicator
    is_staging_redirect = models.BooleanField(
        default=False,
        verbose_name=_("staging redirect"),
        help_text=_("Indicates if email was redirected to staging address"),
    )
    original_recipient = models.EmailField(
        blank=True,
        verbose_name=_("original recipient"),
        help_text=_("Original email address before staging redirect"),
    )

    # Timestamps
    sent_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("sent at"),
        help_text=_("Date and time of actual send"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("created at"),
        help_text=_("Record creation date and time"),
    )
    modified_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_("modified at"),
        help_text=_("Last modification date and time"),
    )

    class Meta:
        db_table = "email_logs"
        verbose_name = _("email log")
        verbose_name_plural = _("email logs")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["tracking_id"]),
            models.Index(fields=["recipient_email"]),
            models.Index(fields=["status"]),
            models.Index(fields=["template_name"]),
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        return f"{self.subject} → {self.recipient_email} ({self.get_status_display()})"

    def mark_as_opened(self):
        """Mark the email as opened and increment the open count."""
        from django.utils import timezone

        if self.opened_at is None:
            self.opened_at = timezone.now()
        self.open_count += 1
        self.save(update_fields=["opened_at", "open_count", "modified_at"])
