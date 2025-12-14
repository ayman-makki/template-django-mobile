from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers

User = get_user_model()


class UserCurrentSerializer(serializers.ModelSerializer):
    """Serializer for the current user's profile."""
    
    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "username",
            "first_name",
            "last_name",
            "phone_number",
            "role",
            "status",
            "preferred_language",
            "firebase_uid",
            "created_at",
            "modified_at",
        ]
        read_only_fields = [
            "id",
            "email",
            "username",
            "role",
            "status",
            "firebase_uid",
            "created_at",
            "modified_at",
        ]


class UserCurrentErrorSerializer(serializers.Serializer):
    """Error serializer for user profile operations."""
    first_name = serializers.ListSerializer(child=serializers.CharField(), required=False)
    last_name = serializers.ListSerializer(child=serializers.CharField(), required=False)
    phone_number = serializers.ListSerializer(child=serializers.CharField(), required=False)
    preferred_language = serializers.ListSerializer(child=serializers.CharField(), required=False)


class UserSyncSerializer(serializers.Serializer):
    """
    Serializer for syncing user profile data from the mobile app.
    
    This is used when the mobile app wants to update the user's profile
    after Firebase authentication.
    """
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    phone_number = serializers.CharField(max_length=20, required=False, allow_blank=True)
    preferred_language = serializers.CharField(max_length=10, required=False, allow_blank=True)
