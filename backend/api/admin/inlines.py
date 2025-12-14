"""
Inline admin classes for api models.

These inlines provide embedded editing capabilities for related models
within the User and DonorProfile admin interfaces.
"""

from django.utils.translation import gettext_lazy as _
from unfold.admin import StackedInline
from unfold.contrib.inlines.admin import NonrelatedTabularInline

from api.models import DonorProfile


class DonorProfileInline(StackedInline):
    """Inline for editing donor profile within User admin."""

    model = DonorProfile
    can_delete = False
    verbose_name_plural = _("Profil donateur")
    fk_name = "user"
