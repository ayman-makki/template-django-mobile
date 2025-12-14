"""Admin configuration for notifications app."""

from django.contrib import admin
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _
from unfold.admin import ModelAdmin
from unfold.decorators import action, display

from .models import NotificationLog, PushToken
from .services import push_notification_service


@admin.register(PushToken)
class PushTokenAdmin(ModelAdmin):
    """Admin for PushToken model."""

    list_display = [
        "user_email",
        "token_preview",
        "device_name",
        "is_active_display",
        "created_at",
    ]
    list_filter = ["is_active", "created_at"]
    search_fields = ["user__email", "user__first_name", "user__last_name", "token", "device_name"]
    readonly_fields = ["token", "created_at", "modified_at"]
    ordering = ["-created_at"]
    actions = ["deactivate_tokens", "send_test_notification"]

    @display(description=_("Utilisateur"))
    def user_email(self, obj):
        return obj.user.email

    @display(description=_("Token"))
    def token_preview(self, obj):
        return f"{obj.token[:40]}..."

    @display(
        description=_("Actif"),
        label={
            True: "success",
            False: "danger",
        },
    )
    def is_active_display(self, obj):
        return obj.is_active

    @action(description=_("Désactiver les tokens sélectionnés"))
    def deactivate_tokens(self, request, queryset):
        count = queryset.update(is_active=False)
        self.message_user(
            request,
            _("%(count)d token(s) désactivé(s).") % {"count": count},
        )

    @action(description=_("Envoyer une notification de test"))
    def send_test_notification(self, request, queryset):
        success_count = 0
        for push_token in queryset.filter(is_active=True):
            logs = push_notification_service.send_to_token(
                push_token=push_token,
                title="Test de notification",
                body="Ceci est une notification de test depuis l'administration.",
                data={"type": "test"},
            )
            if logs.status == NotificationLog.Status.SENT:
                success_count += 1

        self.message_user(
            request,
            _("%(count)d notification(s) de test envoyée(s).") % {"count": success_count},
        )


@admin.register(NotificationLog)
class NotificationLogAdmin(ModelAdmin):
    """Admin for NotificationLog model."""

    list_display = [
        "user_email",
        "title",
        "notification_type_display",
        "status_display",
        "sent_at",
    ]
    list_filter = ["notification_type", "status", "sent_at"]
    search_fields = ["user__email", "title", "body"]
    readonly_fields = [
        "user",
        "push_token",
        "notification_type",
        "title",
        "body",
        "data",
        "status",
        "ticket_id",
        "receipt_id",
        "error_message",
        "sent_at",
    ]
    ordering = ["-sent_at"]

    @display(description=_("Utilisateur"))
    def user_email(self, obj):
        return obj.user.email

    @display(
        description=_("Type"),
        label={
            "general": "secondary",
        },
    )
    def notification_type_display(self, obj):
        return obj.notification_type

    @display(
        description=_("Statut"),
        label={
            "pending": "warning",
            "sent": "success",
            "delivered": "success",
            "failed": "danger",
        },
    )
    def status_display(self, obj):
        return obj.status

    def has_add_permission(self, request):
        """Disable adding notification logs manually."""
        return False

    def has_change_permission(self, request, obj=None):
        """Disable editing notification logs."""
        return False

    def has_delete_permission(self, request, obj=None):
        """Allow deleting old logs."""
        return True
