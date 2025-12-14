"""
Import/Export resources for User and Profile models.

Defines ModelResource classes for django-import-export integration.
"""

from import_export import fields, resources
from import_export.widgets import ForeignKeyWidget

from api.models import Profile, User


class UserResource(resources.ModelResource):
    """Resource for exporting User data."""

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "phone_number",
            "role",
            "status",
            "preferred_language",
            "is_active",
            "is_staff",
            "date_joined",
            "last_login",
            "created_at",
        )
        export_order = fields


class ProfileResource(resources.ModelResource):
    """Resource for exporting Profile data."""

    # Custom fields to export related user data
    user_email = fields.Field(
        column_name="email",
        attribute="user",
        widget=ForeignKeyWidget(User, field="email"),
    )
    user_first_name = fields.Field(
        column_name="first_name",
        attribute="user__first_name",
    )
    user_last_name = fields.Field(
        column_name="last_name",
        attribute="user__last_name",
    )
    user_phone = fields.Field(
        column_name="phone",
        attribute="user__phone_number",
    )

    class Meta:
        model = Profile
        fields = (
            "id",
            "user_email",
            "user_first_name",
            "user_last_name",
            "user_phone",
            "address",
            "postal_code",
            "city",
            "country",
            "bio",
            "created_at",
        )
        export_order = fields

    def dehydrate_user_first_name(self, profile):
        """Get user's first name."""
        return profile.user.first_name if profile.user else ""

    def dehydrate_user_last_name(self, profile):
        """Get user's last name."""
        return profile.user.last_name if profile.user else ""

    def dehydrate_user_phone(self, profile):
        """Get user's phone number."""
        return profile.user.phone_number if profile.user else ""
