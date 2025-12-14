"""
Profile admin configuration.

Enhanced Profile admin with Unfold features for user profile management.
"""

from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _
from import_export.admin import ExportMixin
from unfold.admin import ModelAdmin
from unfold.contrib.import_export.forms import SelectableFieldsExportForm
from unfold.decorators import display

from api.models import Profile

from .resources import ProfileResource


@admin.register(Profile)
class ProfileAdmin(ExportMixin, ModelAdmin):
    """
    Enhanced Profile admin with Unfold features:
    - Custom changelist with clickable columns
    - Fieldsets tabs for organized form layout
    """

    # -------------------------------------------------------------------------
    # Changelist Configuration
    # -------------------------------------------------------------------------
    list_display = [
        "display_header",
        "display_user",
        "display_city_country",
    ]

    search_fields = [
        "user__first_name",
        "user__last_name",
        "user__email",
        "user__phone_number",
        "city",
        "country",
    ]
    autocomplete_fields = ["user"]
    list_per_page = 25

    # -------------------------------------------------------------------------
    # Import/Export Configuration
    # -------------------------------------------------------------------------
    resource_classes = [ProfileResource]
    export_form_class = SelectableFieldsExportForm

    # -------------------------------------------------------------------------
    # Changeform Configuration
    # -------------------------------------------------------------------------

    fieldsets = (
        (
            None,
            {
                "fields": ("user",),
                "description": _("User associated with this profile."),
            },
        ),
        (
            _("Personal Information"),
            {
                "classes": ["tab"],
                "fields": ("photo", "bio"),
                "description": _("Personal information and photo."),
            },
        ),
        (
            _("Address"),
            {
                "classes": ["tab"],
                "fields": ("address", "postal_code", "city", "country"),
                "description": _("Full address information."),
            },
        ),
    )

    # -------------------------------------------------------------------------
    # Custom Display Methods for Changelist
    # -------------------------------------------------------------------------

    @display(description=_("Profile"), header=True)
    def display_header(self, obj):
        """Display user's full name with photo or initials."""
        full_name = obj.user.get_full_name() or obj.user.username
        initials = "".join([n[0].upper() for n in full_name.split()[:2]]) if full_name else "?"

        # Check if profile has a photo
        if obj.photo:
            return [
                full_name,
                obj.bio[:50] + "..." if obj.bio and len(obj.bio) > 50 else obj.bio or _("No bio"),
                initials,
                {
                    "path": obj.photo.url,
                    "height": 32,
                    "width": 32,
                    "borderless": True,
                },
            ]
        return [
            full_name,
            obj.bio[:50] + "..." if obj.bio and len(obj.bio) > 50 else obj.bio or _("No bio"),
            initials,
        ]

    @display(description=_("User"), ordering="user__email")
    def display_user(self, obj):
        """Display email and phone with link to user changeform."""
        if obj.user:
            user_url = reverse("admin:api_user_change", args=[obj.user.pk])
            email = obj.user.email or "-"
            phone = obj.user.phone_number or "-"
            return format_html(
                '<a href="{url}" class="block text-primary-600 hover:text-primary-800 dark:text-primary-400 dark:hover:text-primary-300">'
                '<span class="block">{email}</span>'
                '<span class="block text-xs text-gray-500 dark:text-gray-400">{phone}</span>'
                '</a>',
                url=user_url,
                email=email,
                phone=phone,
            )
        return "-"

    @display(description=_("Location"))
    def display_city_country(self, obj):
        """Display city and country."""
        if obj.city and obj.country:
            return f"{obj.city}, {obj.country}"
        elif obj.city:
            return obj.city
        elif obj.country:
            return obj.country
        return "-"

    # -------------------------------------------------------------------------
    # Query Optimization
    # -------------------------------------------------------------------------

    def get_queryset(self, request):
        """Optimize queryset with annotations and prefetches."""
        queryset = super().get_queryset(request)
        return queryset.select_related("user")
