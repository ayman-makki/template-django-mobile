"""Push notification service using Expo Push API."""

import logging
from typing import Any

from django.conf import settings
from django.contrib.auth import get_user_model
from exponent_server_sdk import (
    DeviceNotRegisteredError,
    PushClient,
    PushMessage,
    PushServerError,
    PushTicketError,
)
from requests.exceptions import ConnectionError, HTTPError

from .models import NotificationLog, NotificationType, PushToken

logger = logging.getLogger(__name__)
User = get_user_model()


class PushNotificationService:
    """
    Service for sending push notifications via Expo Push API.
    
    This service handles:
    - Sending notifications to individual users
    - Sending bulk notifications to multiple users
    - Handling errors and deactivating invalid tokens
    - Logging all notification attempts
    """

    def __init__(self):
        """Initialize the push client."""
        self.client = PushClient()

    def _create_push_message(
        self,
        token: str,
        title: str,
        body: str,
        data: dict[str, Any] | None = None,
        sound: str = "default",
        badge: int | None = None,
        channel_id: str = "default",
    ) -> PushMessage:
        """Create a PushMessage object."""
        return PushMessage(
            to=token,
            title=title,
            body=body,
            data=data or {},
            sound=sound,
            badge=badge,
            channel_id=channel_id,
        )

    def _handle_push_error(
        self,
        push_token: PushToken,
        error: Exception,
        notification_log: NotificationLog | None = None,
    ) -> None:
        """Handle push notification errors."""
        error_message = str(error)

        if isinstance(error, DeviceNotRegisteredError):
            # Mark the token as inactive
            push_token.is_active = False
            push_token.save(update_fields=["is_active", "modified_at"])
            logger.warning(
                f"Device not registered, deactivating token: {push_token.token[:30]}..."
            )
            error_message = "Device not registered - token deactivated"

        elif isinstance(error, PushServerError):
            logger.error(
                f"Push server error: {error.errors}, response: {error.response_data}"
            )
            error_message = f"Server error: {error.errors}"

        elif isinstance(error, PushTicketError):
            logger.error(f"Push ticket error: {error.push_response}")
            error_message = f"Ticket error: {error.push_response}"

        elif isinstance(error, (ConnectionError, HTTPError)):
            logger.error(f"Connection error sending push notification: {error}")
            error_message = f"Connection error: {error}"

        else:
            logger.error(f"Unexpected error sending push notification: {error}")

        # Update notification log if provided
        if notification_log:
            notification_log.status = NotificationLog.Status.FAILED
            notification_log.error_message = error_message
            notification_log.save(update_fields=["status", "error_message"])

    def send_to_token(
        self,
        push_token: PushToken,
        title: str,
        body: str,
        data: dict[str, Any] | None = None,
        notification_type: str = NotificationType.GENERAL,
    ) -> NotificationLog:
        """
        Send a push notification to a specific token.
        
        Args:
            push_token: The PushToken object to send to
            title: Notification title
            body: Notification body
            data: Additional data to send with the notification
            notification_type: Type of notification for logging
            
        Returns:
            NotificationLog object with the result
        """
        # Create notification log
        notification_log = NotificationLog.objects.create(
            user=push_token.user,
            push_token=push_token,
            notification_type=notification_type,
            title=title,
            body=body,
            data=data or {},
            status=NotificationLog.Status.PENDING,
        )

        try:
            message = self._create_push_message(
                token=push_token.token,
                title=title,
                body=body,
                data=data,
            )

            response = self.client.publish(message)

            # Validate the response
            response.validate_response()

            # Update notification log with success
            notification_log.status = NotificationLog.Status.SENT
            notification_log.ticket_id = response.id if hasattr(response, "id") else ""
            notification_log.save(update_fields=["status", "ticket_id"])

            logger.info(
                f"Push notification sent to {push_token.user.email}: {title}"
            )

        except Exception as e:
            self._handle_push_error(push_token, e, notification_log)

        return notification_log

    def send_to_user(
        self,
        user: User,
        title: str,
        body: str,
        data: dict[str, Any] | None = None,
        notification_type: str = NotificationType.GENERAL,
    ) -> list[NotificationLog]:
        """
        Send a push notification to all active tokens of a user.
        
        Args:
            user: The User object to send to
            title: Notification title
            body: Notification body
            data: Additional data to send with the notification
            notification_type: Type of notification for logging
            
        Returns:
            List of NotificationLog objects with the results
        """
        logs = []
        active_tokens = PushToken.objects.filter(user=user, is_active=True)

        if not active_tokens.exists():
            logger.debug(f"No active push tokens for user {user.email}")
            return logs

        for push_token in active_tokens:
            log = self.send_to_token(
                push_token=push_token,
                title=title,
                body=body,
                data=data,
                notification_type=notification_type,
            )
            logs.append(log)

        return logs

    def send_to_users(
        self,
        users: list[User],
        title: str,
        body: str,
        data: dict[str, Any] | None = None,
        notification_type: str = NotificationType.GENERAL,
    ) -> list[NotificationLog]:
        """
        Send a push notification to multiple users.
        
        Args:
            users: List of User objects to send to
            title: Notification title
            body: Notification body
            data: Additional data to send with the notification
            notification_type: Type of notification for logging
            
        Returns:
            List of NotificationLog objects with the results
        """
        logs = []
        for user in users:
            user_logs = self.send_to_user(
                user=user,
                title=title,
                body=body,
                data=data,
                notification_type=notification_type,
            )
            logs.extend(user_logs)
        return logs



# Singleton instance for easy access
push_notification_service = PushNotificationService()
