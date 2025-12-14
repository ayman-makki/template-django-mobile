"""API views for push notifications."""

import logging

from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import NotificationLog, PushToken
from .serializers import (
    NotificationLogSerializer,
    PushTokenRegisterSerializer,
    PushTokenSerializer,
    PushTokenUnregisterSerializer,
)

logger = logging.getLogger(__name__)


@extend_schema_view(
    list=extend_schema(
        summary="List user's push tokens",
        description="Get all push tokens registered for the current user.",
    ),
)
class PushTokenViewSet(viewsets.GenericViewSet):
    """
    ViewSet for managing push tokens.
    
    Provides endpoints to:
    - Register a new push token
    - Unregister a push token
    - List user's push tokens
    """

    queryset = PushToken.objects.all()
    serializer_class = PushTokenSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Filter to only show the current user's tokens."""
        return self.queryset.filter(user=self.request.user)

    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == "register":
            return PushTokenRegisterSerializer
        elif self.action == "unregister":
            return PushTokenUnregisterSerializer
        return super().get_serializer_class()

    def list(self, request, *args, **kwargs):
        """List all push tokens for the current user."""
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @extend_schema(
        request=PushTokenRegisterSerializer,
        responses={
            201: PushTokenSerializer,
            200: PushTokenSerializer,
        },
        summary="Register push token",
        description="Register a new push token for the current user. "
        "If the token already exists for this user, it will be reactivated.",
    )
    @action(methods=["post"], detail=False)
    def register(self, request, *args, **kwargs):
        """
        Register a push token for the current user.
        
        If the token already exists:
        - For the same user: reactivate it
        - For a different user: transfer it to the current user
        """
        serializer = PushTokenRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        token = serializer.validated_data["token"]
        device_id = serializer.validated_data.get("device_id", "")
        device_name = serializer.validated_data.get("device_name", "")

        # Check if token already exists
        existing_token = PushToken.objects.filter(token=token).first()

        if existing_token:
            if existing_token.user == request.user:
                # Same user - just reactivate
                existing_token.is_active = True
                existing_token.device_id = device_id or existing_token.device_id
                existing_token.device_name = device_name or existing_token.device_name
                existing_token.save()
                logger.info(f"Reactivated push token for user {request.user.email}")
                return Response(
                    PushTokenSerializer(existing_token).data,
                    status=status.HTTP_200_OK,
                )
            else:
                # Different user - transfer the token
                existing_token.user = request.user
                existing_token.is_active = True
                existing_token.device_id = device_id or existing_token.device_id
                existing_token.device_name = device_name or existing_token.device_name
                existing_token.save()
                logger.info(
                    f"Transferred push token to user {request.user.email}"
                )
                return Response(
                    PushTokenSerializer(existing_token).data,
                    status=status.HTTP_200_OK,
                )

        # Create new token
        push_token = PushToken.objects.create(
            user=request.user,
            token=token,
            device_id=device_id,
            device_name=device_name,
        )
        logger.info(f"Registered new push token for user {request.user.email}")

        return Response(
            PushTokenSerializer(push_token).data,
            status=status.HTTP_201_CREATED,
        )

    @extend_schema(
        request=PushTokenUnregisterSerializer,
        responses={
            204: None,
            404: {"description": "Token not found"},
        },
        summary="Unregister push token",
        description="Unregister (deactivate) a push token for the current user.",
    )
    @action(methods=["post"], detail=False)
    def unregister(self, request, *args, **kwargs):
        """Unregister (deactivate) a push token."""
        serializer = PushTokenUnregisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        token = serializer.validated_data["token"]

        # Find and deactivate the token
        push_token = PushToken.objects.filter(
            user=request.user,
            token=token,
        ).first()

        if not push_token:
            return Response(
                {"detail": "Token not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        push_token.is_active = False
        push_token.save(update_fields=["is_active", "modified_at"])
        logger.info(f"Unregistered push token for user {request.user.email}")

        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema_view(
    list=extend_schema(
        summary="List notification history",
        description="Get the notification history for the current user.",
    ),
)
class NotificationLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing notification history.
    
    Provides read-only access to the user's notification logs.
    """

    queryset = NotificationLog.objects.all()
    serializer_class = NotificationLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Filter to only show the current user's notifications."""
        return self.queryset.filter(user=self.request.user).order_by("-sent_at")
