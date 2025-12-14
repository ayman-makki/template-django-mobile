"""Serializers for push notifications API."""

from rest_framework import serializers

from .models import NotificationLog, PushToken


class PushTokenSerializer(serializers.ModelSerializer):
    """Serializer for PushToken model."""

    class Meta:
        model = PushToken
        fields = [
            "id",
            "token",
            "device_id",
            "device_name",
            "is_active",
            "created_at",
            "modified_at",
        ]
        read_only_fields = ["id", "is_active", "created_at", "modified_at"]


class PushTokenRegisterSerializer(serializers.Serializer):
    """Serializer for registering a push token."""

    token = serializers.CharField(
        max_length=255,
        help_text="Expo Push Token (ExponentPushToken[xxx])",
    )
    device_id = serializers.CharField(
        max_length=255,
        required=False,
        allow_blank=True,
        help_text="Unique device identifier (optional)",
    )
    device_name = serializers.CharField(
        max_length=255,
        required=False,
        allow_blank=True,
        help_text="Device name (optional)",
    )

    def validate_token(self, value):
        """Validate that the token looks like an Expo push token."""
        if not value.startswith("ExponentPushToken[") and not value.startswith("ExpoPushToken["):
            raise serializers.ValidationError(
                "Invalid token format. Expected ExponentPushToken[xxx] or ExpoPushToken[xxx]"
            )
        return value


class PushTokenUnregisterSerializer(serializers.Serializer):
    """Serializer for unregistering a push token."""

    token = serializers.CharField(
        max_length=255,
        help_text="Expo Push Token to unregister",
    )


class NotificationLogSerializer(serializers.ModelSerializer):
    """Serializer for NotificationLog model."""

    notification_type_display = serializers.CharField(
        source="get_notification_type_display",
        read_only=True,
    )
    status_display = serializers.CharField(
        source="get_status_display",
        read_only=True,
    )

    class Meta:
        model = NotificationLog
        fields = [
            "id",
            "notification_type",
            "notification_type_display",
            "title",
            "body",
            "data",
            "status",
            "status_display",
            "sent_at",
        ]
        read_only_fields = fields
