import logging
from typing import Any

from django.conf import settings
from django.contrib.contenttypes.models import ContentType
from django.core.mail import EmailMultiAlternatives
from django.db import models
from django.template.loader import render_to_string
from django.utils import timezone
from django.utils.html import strip_tags

from .models import EmailLog

logger = logging.getLogger(__name__)


class EmailService:
    """
    Service for sending emails with tracking and staging support.

    Features:
    - Automatic staging detection and email redirection
    - Database logging of all sent emails
    - Open tracking via tracking pixel
    - Support for related objects
    - HTML and plain text email support
    """

    @classmethod
    def send(
        cls,
        recipient_email: str,
        subject: str,
        template_name: str = EmailLog.TemplateType.GENERIC,
        context: dict[str, Any] | None = None,
        recipient_user: Any | None = None,
        related_object: models.Model | None = None,
        from_email: str | None = None,
    ) -> EmailLog:
        """
        Send an email and log it to the database.

        Args:
            recipient_email: The recipient's email address
            subject: Email subject line
            template_name: Template type from EmailLog.TemplateType
            context: Dictionary of context variables for the template
            recipient_user: Optional User instance for the recipient
            related_object: Optional related model instance
            from_email: Optional sender email (defaults to DEFAULT_FROM_EMAIL)

        Returns:
            EmailLog instance with the result of the send operation
        """
        context = context or {}
        from_email = from_email or settings.DEFAULT_FROM_EMAIL

        # Create the email log entry first
        email_log = cls._create_email_log(
            recipient_email=recipient_email,
            subject=subject,
            template_name=template_name,
            context=context,
            recipient_user=recipient_user,
            related_object=related_object,
        )

        # Handle staging redirect
        actual_recipient = cls._get_actual_recipient(email_log)

        # Render the email content with tracking pixel
        html_content, text_content = cls._render_email(
            template_name=template_name,
            context=context,
            email_log=email_log,
        )

        # Update the log with rendered content
        email_log.html_content = html_content
        email_log.text_content = text_content
        email_log.save(update_fields=["html_content", "text_content"])

        # Send the email
        try:
            cls._send_email(
                from_email=from_email,
                to_email=actual_recipient,
                subject=cls._get_subject_with_prefix(subject, email_log),
                html_content=html_content,
                text_content=text_content,
            )
            email_log.status = EmailLog.Status.SENT
            email_log.sent_at = timezone.now()
            email_log.save(update_fields=["status", "sent_at", "modified_at"])
            logger.info(f"Email sent successfully: {email_log}")
        except Exception as e:
            email_log.status = EmailLog.Status.FAILED
            email_log.error_message = str(e)
            email_log.save(update_fields=["status", "error_message", "modified_at"])
            logger.error(f"Failed to send email: {email_log} - Error: {e}")

        return email_log

    @classmethod
    def _create_email_log(
        cls,
        recipient_email: str,
        subject: str,
        template_name: str,
        context: dict[str, Any],
        recipient_user: Any | None,
        related_object: models.Model | None,
    ) -> EmailLog:
        """Create an EmailLog entry."""
        email_log = EmailLog(
            recipient_email=recipient_email,
            subject=subject,
            template_name=template_name,
            context_data=cls._serialize_context(context),
            recipient_user=recipient_user,
            html_content="",  # Will be filled after rendering
            text_content="",
        )

        # Set related object if provided
        if related_object is not None:
            email_log.content_type = ContentType.objects.get_for_model(related_object)
            email_log.object_id = related_object.pk

        # Handle staging redirect
        if cls._is_staging():
            staging_email = getattr(settings, "STAGING_EMAIL_RECIPIENT", "")
            if staging_email:
                email_log.is_staging_redirect = True
                email_log.original_recipient = recipient_email

        email_log.save()
        return email_log

    @classmethod
    def _get_actual_recipient(cls, email_log: EmailLog) -> str:
        """Get the actual recipient email, considering staging redirect."""
        if email_log.is_staging_redirect:
            return settings.STAGING_EMAIL_RECIPIENT
        return email_log.recipient_email

    @classmethod
    def _get_subject_with_prefix(cls, subject: str, email_log: EmailLog) -> str:
        """Add staging prefix to subject if in staging mode."""
        prefix = getattr(settings, "EMAIL_SUBJECT_PREFIX", "")
        if email_log.is_staging_redirect:
            # Add original recipient info in staging
            return f"{prefix}[To: {email_log.original_recipient}] {subject}"
        return f"{prefix}{subject}"

    @classmethod
    def _render_email(
        cls,
        template_name: str,
        context: dict[str, Any],
        email_log: EmailLog,
    ) -> tuple[str, str]:
        """Render the email HTML and text content."""
        # Build the tracking pixel URL
        tracking_url = cls._get_tracking_url(email_log)

        # Prepare template context
        template_context = {
            **context,
            "tracking_pixel_url": tracking_url,
            "app_name": "Django Expo Template",
            "current_year": timezone.now().year,
            "site_url": getattr(settings, "SITE_BASE_URL", ""),
        }

        # Render HTML template
        html_template = f"emails/base.html"
        html_content = render_to_string(html_template, template_context)

        # Render text template or strip HTML
        try:
            text_template = f"emails/base.txt"
            text_content = render_to_string(text_template, template_context)
        except Exception:
            # Fallback to stripping HTML tags
            text_content = strip_tags(html_content)

        return html_content, text_content

    @classmethod
    def _get_tracking_url(cls, email_log: EmailLog) -> str:
        """Generate the tracking pixel URL."""
        base_url = getattr(settings, "SITE_BASE_URL", "")
        return f"{base_url}/api/emails/track/open/{email_log.tracking_id}.png"

    @classmethod
    def _send_email(
        cls,
        from_email: str,
        to_email: str,
        subject: str,
        html_content: str,
        text_content: str,
    ) -> None:
        """Send the actual email using Django's email backend."""
        email = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=from_email,
            to=[to_email],
        )
        email.attach_alternative(html_content, "text/html")
        email.send(fail_silently=False)

    @classmethod
    def _is_staging(cls) -> bool:
        """Check if the application is running in staging mode."""
        environment = getattr(settings, "ENVIRONMENT", "development")
        return environment == "staging"

    @classmethod
    def _serialize_context(cls, context: dict[str, Any]) -> dict[str, Any]:
        """Serialize context data for JSON storage."""
        serialized = {}
        for key, value in context.items():
            if isinstance(value, models.Model):
                # Store model reference as string
                serialized[key] = f"{value.__class__.__name__}:{value.pk}"
            elif hasattr(value, "isoformat"):
                # Handle datetime objects
                serialized[key] = value.isoformat()
            else:
                try:
                    # Try to serialize directly
                    import json

                    json.dumps(value)
                    serialized[key] = value
                except (TypeError, ValueError):
                    # Fallback to string representation
                    serialized[key] = str(value)
        return serialized

    @classmethod
    def send_welcome_email(
        cls,
        user: Any,
    ) -> EmailLog:
        """Send a welcome email to a new user."""
        return cls.send(
            recipient_email=user.email,
            subject="Welcome to Django Expo Template",
            template_name=EmailLog.TemplateType.WELCOME,
            context={
                "user_name": user.get_full_name() or user.username,
            },
            recipient_user=user,
            related_object=user,
        )

    @classmethod
    def send_password_reset_email(
        cls,
        user: Any,
        reset_url: str,
    ) -> EmailLog:
        """Send a password reset email."""
        return cls.send(
            recipient_email=user.email,
            subject="Password Reset Request",
            template_name=EmailLog.TemplateType.PASSWORD_RESET,
            context={
                "user_name": user.get_full_name() or user.username,
                "reset_url": reset_url,
            },
            recipient_user=user,
            related_object=user,
        )

    @classmethod
    def send_account_validation_email(
        cls,
        user: Any,
        validation_url: str,
    ) -> EmailLog:
        """Send an account validation email."""
        return cls.send(
            recipient_email=user.email,
            subject="Validate Your Account",
            template_name=EmailLog.TemplateType.ACCOUNT_VALIDATION,
            context={
                "user_name": user.get_full_name() or user.username,
                "validation_url": validation_url,
            },
            recipient_user=user,
            related_object=user,
        )
