from django.contrib.auth import get_user_model
from django.db import connection
from drf_spectacular.utils import extend_schema
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .serializers import (
    UserCurrentSerializer,
    UserCurrentErrorSerializer,
    UserSyncSerializer,
)

User = get_user_model()


class UserViewSet(
    viewsets.GenericViewSet,
):
    """
    ViewSet for user operations.
    
    Users are created automatically when they authenticate with Firebase.
    This ViewSet provides endpoints to:
    - Get/update the current user's profile
    - Sync additional profile data from the mobile app
    - Delete the user's account
    """
    queryset = User.objects.all()
    serializer_class = UserCurrentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(pk=self.request.user.pk)

    def get_serializer_class(self):
        if self.action == "me":
            return UserCurrentSerializer
        elif self.action == "sync":
            return UserSyncSerializer
        return super().get_serializer_class()

    @extend_schema(
        responses={
            200: UserCurrentSerializer,
            400: UserCurrentErrorSerializer,
        }
    )
    @action(["get", "put", "patch"], detail=False)
    def me(self, request, *args, **kwargs):
        """
        Get or update the current user's profile.
        
        GET: Returns the current user's profile data
        PUT: Full update of the user's profile
        PATCH: Partial update of the user's profile
        """
        if request.method == "GET":
            serializer = self.get_serializer(self.request.user)
            return Response(serializer.data)
        elif request.method == "PUT":
            serializer = self.get_serializer(
                self.request.user, data=request.data, partial=False
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data)
        elif request.method == "PATCH":
            serializer = self.get_serializer(
                self.request.user, data=request.data, partial=True
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data)

    @extend_schema(
        request=UserSyncSerializer,
        responses={
            200: UserCurrentSerializer,
        }
    )
    @action(["post"], url_path="sync", detail=False)
    def sync(self, request, *args, **kwargs):
        """
        Sync user profile data from the mobile app.
        
        This endpoint is called after Firebase authentication to sync
        additional user data (name, phone, etc.) with the Django backend.
        It can be used for initial profile setup or updates.
        """
        serializer = UserSyncSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        data = serializer.validated_data
        
        # Update user fields if provided
        updated_fields = []
        
        if "first_name" in data and data["first_name"]:
            user.first_name = data["first_name"]
            updated_fields.append("first_name")
            
        if "last_name" in data and data["last_name"]:
            user.last_name = data["last_name"]
            updated_fields.append("last_name")
            
        if "phone_number" in data and data["phone_number"]:
            user.phone_number = data["phone_number"]
            updated_fields.append("phone_number")
            
        if "preferred_language" in data and data["preferred_language"]:
            user.preferred_language = data["preferred_language"]
            updated_fields.append("preferred_language")
        
        if updated_fields:
            user.save(update_fields=updated_fields)
        
        # Return the updated user profile
        return Response(UserCurrentSerializer(user).data)

    @extend_schema(
        responses={
            204: None,
        }
    )
    @action(["delete"], url_path="delete-account", detail=False)
    def delete_account(self, request, *args, **kwargs):
        """
        Delete the current user's account.
        
        This will permanently delete the user from Django.
        Note: The Firebase account should be deleted separately from the mobile app.
        """
        self.request.user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(
    responses={
        200: {
            "type": "object",
            "properties": {
                "status": {"type": "string", "example": "healthy"},
                "database": {"type": "string", "example": "connected"},
            },
        },
        503: {
            "type": "object",
            "properties": {
                "status": {"type": "string", "example": "unhealthy"},
                "database": {"type": "string", "example": "disconnected"},
            },
        },
    },
    description="Health check endpoint for container orchestration and load balancers",
)
@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    """
    Health check endpoint that verifies the application and database connectivity.
    Used by Docker healthcheck, Kubernetes probes, and load balancers.
    """
    try:
        # Check database connectivity
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        
        return Response(
            {"status": "healthy", "database": "connected"},
            status=status.HTTP_200_OK,
        )
    except Exception:
        return Response(
            {"status": "unhealthy", "database": "disconnected"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
