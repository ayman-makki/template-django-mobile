"""Models for push notifications."""

from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class PushToken(models.Model):
    """
    Store Expo push tokens for users.
    
    Each user can have multiple push tokens (one per device).
    Tokens are used to send push notifications via Expo Push Service.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="push_tokens",
        verbose_name=_("utilisateur"),
        help_text=_("Utilisateur propriétaire de ce token"),
    )
    token = models.CharField(
        max_length=255,
        unique=True,
        verbose_name=_("token"),
        help_text=_("Token Expo Push (ExponentPushToken[xxx])"),
    )
    device_id = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("identifiant appareil"),
        help_text=_("Identifiant unique de l'appareil (optionnel)"),
    )
    device_name = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("nom de l'appareil"),
        help_text=_("Nom de l'appareil (ex: iPhone de Jean)"),
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_("actif"),
        help_text=_("Indique si le token est actif et peut recevoir des notifications"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("date de création"),
        help_text=_("Date et heure d'enregistrement du token"),
    )
    modified_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_("date de modification"),
        help_text=_("Date et heure de la dernière modification"),
    )

    class Meta:
        db_table = "push_tokens"
        verbose_name = _("token push")
        verbose_name_plural = _("tokens push")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.email} - {self.token[:30]}..."


class NotificationType(models.TextChoices):
    """Types of notifications that can be sent."""
    GENERAL = "general", _("Général")


class NotificationLog(models.Model):
    """
    Log of sent notifications for tracking and debugging.
    
    This model stores a history of all push notifications sent,
    including their status and any error messages.
    """

    class Status(models.TextChoices):
        PENDING = "pending", _("En attente")
        SENT = "sent", _("Envoyé")
        DELIVERED = "delivered", _("Délivré")
        FAILED = "failed", _("Échoué")

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notification_logs",
        verbose_name=_("utilisateur"),
        help_text=_("Utilisateur destinataire de la notification"),
    )
    push_token = models.ForeignKey(
        PushToken,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="notification_logs",
        verbose_name=_("token push"),
        help_text=_("Token utilisé pour envoyer la notification"),
    )
    notification_type = models.CharField(
        max_length=30,
        choices=NotificationType.choices,
        default=NotificationType.GENERAL,
        verbose_name=_("type de notification"),
        help_text=_("Type de notification envoyée"),
    )
    title = models.CharField(
        max_length=255,
        verbose_name=_("titre"),
        help_text=_("Titre de la notification"),
    )
    body = models.TextField(
        verbose_name=_("corps"),
        help_text=_("Corps du message de la notification"),
    )
    data = models.JSONField(
        default=dict,
        blank=True,
        verbose_name=_("données"),
        help_text=_("Données JSON supplémentaires envoyées avec la notification"),
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name=_("statut"),
        help_text=_("Statut de la notification"),
    )
    ticket_id = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("ID ticket"),
        help_text=_("ID du ticket Expo Push pour le suivi"),
    )
    receipt_id = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("ID reçu"),
        help_text=_("ID du reçu Expo Push"),
    )
    error_message = models.TextField(
        blank=True,
        verbose_name=_("message d'erreur"),
        help_text=_("Message d'erreur en cas d'échec"),
    )
    sent_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("date d'envoi"),
        help_text=_("Date et heure d'envoi de la notification"),
    )

    class Meta:
        db_table = "notification_logs"
        verbose_name = _("log de notification")
        verbose_name_plural = _("logs de notifications")
        ordering = ["-sent_at"]
        indexes = [
            models.Index(fields=["user", "-sent_at"]),
            models.Index(fields=["notification_type", "-sent_at"]),
            models.Index(fields=["status", "-sent_at"]),
        ]

    def __str__(self):
        return f"{self.user.email} - {self.title} ({self.get_status_display()})"
