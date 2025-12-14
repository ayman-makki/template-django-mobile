from django.contrib import admin
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _
from unfold.admin import ModelAdmin

from .models import EmailLog


@admin.register(EmailLog)
class EmailLogAdmin(ModelAdmin):
    """Admin interface for EmailLog model."""

    list_display = [
        "subject",
        "recipient_display",
        "template_name",
        "status_badge",
        "open_status",
        "sent_at",
        "created_at",
    ]
    list_filter = [
        "status",
        "template_name",
        "is_staging_redirect",
        "created_at",
        "sent_at",
    ]
    search_fields = [
        "subject",
        "recipient_email",
        "original_recipient",
        "recipient_user__email",
        "recipient_user__first_name",
        "recipient_user__last_name",
    ]
    readonly_fields = [
        "tracking_id",
        "html_content_preview",
        "text_content",
        "context_data",
        "opened_at",
        "open_count",
        "sent_at",
        "created_at",
        "modified_at",
        "error_message",
        "is_staging_redirect",
        "original_recipient",
    ]
    ordering = ["-created_at"]
    date_hierarchy = "created_at"

    fieldsets = (
        (
            _("Destinataire"),
            {
                "fields": (
                    "recipient_email",
                    "recipient_user",
                    "is_staging_redirect",
                    "original_recipient",
                )
            },
        ),
        (
            _("Contenu"),
            {
                "fields": (
                    "subject",
                    "template_name",
                    "context_data",
                    "html_content_preview",
                    "text_content",
                )
            },
        ),
        (
            _("Objet lié"),
            {
                "fields": (
                    "content_type",
                    "object_id",
                ),
                "classes": ("collapse",),
            },
        ),
        (
            _("Statut et suivi"),
            {
                "fields": (
                    "status",
                    "error_message",
                    "tracking_id",
                    "opened_at",
                    "open_count",
                )
            },
        ),
        (
            _("Dates"),
            {
                "fields": (
                    "sent_at",
                    "created_at",
                    "modified_at",
                )
            },
        ),
    )

    def recipient_display(self, obj):
        """Display recipient with staging indicator."""
        if obj.is_staging_redirect:
            return format_html(
                '<span title="Original: {}">{} <span style="color: #f59e0b;">⚠️ Staging</span></span>',
                obj.original_recipient,
                obj.recipient_email,
            )
        return obj.recipient_email

    recipient_display.short_description = _("Destinataire")
    recipient_display.admin_order_field = "recipient_email"

    def status_badge(self, obj):
        """Display status as a colored badge."""
        colors = {
            EmailLog.Status.PENDING: "#6b7280",  # gray
            EmailLog.Status.SENT: "#10b981",  # green
            EmailLog.Status.FAILED: "#ef4444",  # red
        }
        color = colors.get(obj.status, "#6b7280")
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; '
            'border-radius: 4px; font-size: 11px;">{}</span>',
            color,
            obj.get_status_display(),
        )

    status_badge.short_description = _("Statut")
    status_badge.admin_order_field = "status"

    def open_status(self, obj):
        """Display open tracking status."""
        if obj.open_count > 0:
            return format_html(
                '<span style="color: #10b981;">✓ Ouvert ({} fois)</span>',
                obj.open_count,
            )
        return format_html(
            '<span style="color: {};">{}</span>',
            "#6b7280",
            "Non ouvert",
        )

    open_status.short_description = _("Ouverture")

    def html_content_preview(self, obj):
        """Display HTML content in an iframe for preview."""
        if obj.html_content:
            # Escape the HTML content for safe embedding
            return format_html(
                '<iframe srcdoc="{}" style="width: 100%; height: 500px; border: 1px solid #ddd; '
                'border-radius: 4px;"></iframe>',
                obj.html_content.replace('"', "&quot;"),
            )
        return "-"

    html_content_preview.short_description = _("Aperçu HTML")

    def has_add_permission(self, request):
        """Disable manual creation of email logs."""
        return False

    def has_change_permission(self, request, obj=None):
        """Allow viewing but not editing."""
        return False

    def has_delete_permission(self, request, obj=None):
        """Allow deletion for cleanup."""
        return True
