"""
User admin configuration.

Enhanced User admin with Unfold features for the custom User model.
"""

from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group
from django.db.models import Count, Q
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _
from import_export.admin import ExportMixin
from unfold.admin import ModelAdmin
from unfold.contrib.import_export.forms import SelectableFieldsExportForm
from unfold.decorators import action, display
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm

from api.models import User
from emails.services import EmailService

from .inlines import DonorProfileInline
from .resources import UserResource


@admin.register(User)
class UserAdmin(ExportMixin, BaseUserAdmin, ModelAdmin):
    """
    Enhanced User admin with Unfold features:
    - Custom changelist with header display, badges, and clickable columns
    - Organized fieldsets with tabs
    - Inline donor profile editing
    - Query optimization with annotations
    """

    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm

    # -------------------------------------------------------------------------
    # Changelist Configuration
    # -------------------------------------------------------------------------
    list_display = [
        "display_header",
        "display_contact",
        "display_role",
        "display_status",
        "display_created_at",
    ]
    list_display_links = ["display_header"]
    list_filter = [
        "role",
        "status",
        "is_active",
        "is_staff",
        "created_at",
    ]
    search_fields = ["username", "email", "first_name", "last_name", "phone_number"]
    ordering = ["-created_at"]
    list_per_page = 25
    date_hierarchy = "created_at"

    # -------------------------------------------------------------------------
    # Import/Export Configuration
    # -------------------------------------------------------------------------
    resource_classes = [UserResource]
    export_form_class = SelectableFieldsExportForm

    # -------------------------------------------------------------------------
    # Changeform Configuration
    # -------------------------------------------------------------------------
    inlines = [DonorProfileInline]
    readonly_fields = ["created_at", "modified_at", "last_login", "date_joined"]

    fieldsets = (
        (
            None,
            {
                "fields": ("username", "password"),
                "description": _("Identifiants de connexion de l'utilisateur."),
            },
        ),
        (
            _("Informations personnelles"),
            {
                "classes": ["tab"],
                "fields": ("first_name", "last_name", "email", "phone_number"),
                "description": _("Informations de contact de l'utilisateur."),
            },
        ),
        (
            _("Rôle et statut"),
            {
                "classes": ["tab"],
                "fields": ("role", "status", "preferred_language"),
                "description": _("Rôle et statut de validation du compte."),
            },
        ),
        (
            _("Permissions"),
            {
                "classes": ["tab"],
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
                "description": _("Permissions et accès de l'utilisateur."),
            },
        ),
        (
            _("Dates importantes"),
            {
                "classes": ["tab"],
                "fields": ("last_login", "date_joined", "created_at", "modified_at"),
                "description": _("Historique des dates importantes du compte."),
            },
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "password1",
                    "password2",
                    "first_name",
                    "last_name",
                    "phone_number",
                    "role",
                    "status",
                ),
            },
        ),
    )

    # -------------------------------------------------------------------------
    # Custom Display Methods for Changelist
    # -------------------------------------------------------------------------

    @display(description=_("Utilisateur"), header=True)
    def display_header(self, obj):
        """Display user's full name with initials avatar."""
        full_name = obj.get_full_name() or obj.username
        initials = "".join([n[0].upper() for n in full_name.split()[:2]]) if full_name else "?"

        return [
            full_name,
            obj.username,
            initials,
        ]

    @display(description=_("Contact"), ordering="email")
    def display_contact(self, obj):
        """Display email and phone number."""
        email = obj.email or "-"
        phone = obj.phone_number if obj.phone_number != "0000000000" else "-"
        return format_html(
            '<span class="block">{email}</span>'
            '<span class="block text-xs text-gray-500 dark:text-gray-400">{phone}</span>',
            email=email,
            phone=phone,
        )

    @display(description=_("Rôle"), ordering="role", label={
            User.Role.ADMIN.label: "danger",
            User.Role.SECRETARY.label: "warning",
            User.Role.DONOR.label: "info",
        })
    def display_role(self, obj):
        """Display role with appropriate badge color using Unfold labels."""
        return obj.get_role_display()

    @display(description=_("Statut"), ordering="status", label={
            User.Status.VALIDATED.label: "success",
            User.Status.PENDING.label: "warning",
            User.Status.SUSPENDED.label: "danger",
        })
    def display_status(self, obj):
        """Display status with appropriate badge color using Unfold labels."""
        return obj.get_status_display()

    @display(description=_("Parrainages"), ordering="sponsorships_count", label="info")
    def display_sponsorships_count(self, obj):
        """Display count of active sponsorships."""
        count = getattr(obj, "sponsorships_count", 0)
        if count > 0:
            return str(count)
        return "-"

    @display(description=_("Créé le"), ordering="created_at")
    def display_created_at(self, obj):
        """Display creation date formatted."""
        if obj.created_at:
            return format_html(
                '<span class="text-gray-600 dark:text-gray-400">{date}</span>',
                date=obj.created_at.strftime("%d/%m/%Y"),
            )
        return "-"

    # -------------------------------------------------------------------------
    # Admin Actions
    # -------------------------------------------------------------------------
    actions = ["send_test_email"]

    @action(description=_("Envoyer un email de test"))
    def send_test_email(self, request, queryset):
        """Send a test email to selected users."""
        success_count = 0
        error_count = 0
        skipped_count = 0

        for user in queryset:
            if not user.email:
                skipped_count += 1
                continue

            try:
                subject = "Email de test - Sourire d'Orphelins"
                email_log = EmailService.send(
                    recipient_email=user.email,
                    subject=subject,
                    template_name="generic",
                    context={
                        "subject": subject,
                        "title": "Email de test",
                        "user_name": user.get_full_name() or user.username,
                        "message": (
                            "Ceci est un email de test envoyé depuis l'interface "
                            "d'administration de Sourire d'Orphelins.<br><br>"
                            "Si vous recevez cet email, la configuration email "
                            "fonctionne correctement."
                        ),
                    },
                    recipient_user=user,
                )
                if email_log.status == "sent":
                    success_count += 1
                else:
                    error_count += 1
            except Exception:
                error_count += 1

        # Display result messages
        if success_count:
            self.message_user(
                request,
                _("%(count)d email(s) de test envoyé(s) avec succès.")
                % {"count": success_count},
                messages.SUCCESS,
            )
        if error_count:
            self.message_user(
                request,
                _("%(count)d email(s) n'ont pas pu être envoyé(s).")
                % {"count": error_count},
                messages.ERROR,
            )
        if skipped_count:
            self.message_user(
                request,
                _("%(count)d utilisateur(s) ignoré(s) (pas d'adresse email).")
                % {"count": skipped_count},
                messages.WARNING,
            )

    # -------------------------------------------------------------------------
    # Query Optimization
    # -------------------------------------------------------------------------

    def get_queryset(self, request):
        """Optimize queryset with annotations and prefetches."""
        queryset = super().get_queryset(request)
        return queryset.select_related("donor_profile").prefetch_related(
            "groups",
        )
