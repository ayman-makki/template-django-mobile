"""
Custom admin filters for api models.

These filters provide advanced filtering capabilities for the User
and DonorProfile admin interfaces.
"""

from django.contrib import admin
from django.utils.translation import gettext_lazy as _


# =============================================================================
# User Filters
# =============================================================================


class HasDonorProfileFilter(admin.SimpleListFilter):
    """Filter users by whether they have a donor profile."""

    title = _("Profil donateur")
    parameter_name = "has_donor_profile"

    def lookups(self, request, model_admin):
        return [
            ("yes", _("Avec profil")),
            ("no", _("Sans profil")),
        ]

    def queryset(self, request, queryset):
        if self.value() == "yes":
            return queryset.filter(donor_profile__isnull=False)
        if self.value() == "no":
            return queryset.filter(donor_profile__isnull=True)
        return queryset


class HasActiveSponsorshipsFilter(admin.SimpleListFilter):
    """Filter users by whether they have active sponsorships."""

    title = _("Parrainages actifs")
    parameter_name = "has_active_sponsorships"

    def lookups(self, request, model_admin):
        return [
            ("yes", _("Oui")),
            ("no", _("Non")),
        ]

    def queryset(self, request, queryset):
        if self.value() == "yes":
            return queryset.filter(
                donor_profile__sponsorships__is_active=True
            ).distinct()
        if self.value() == "no":
            return queryset.exclude(
                donor_profile__sponsorships__is_active=True
            ).distinct()
        return queryset


# =============================================================================
# DonorProfile Filters
# =============================================================================
