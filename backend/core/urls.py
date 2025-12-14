from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path

from api.urls import urlpatterns as api_urlpatterns

urlpatterns = (
    [
        path("api/", include(api_urlpatterns)),
        path("api/emails/", include("emails.urls", namespace="emails")),
        path("api/notifications/", include("notifications.urls")),
        path("i18n/", include("django.conf.urls.i18n")),
    ]
    + i18n_patterns(
        path("admin/", admin.site.urls),
    )
)

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Serve private media files in development (stored in media/private/)
    urlpatterns += static("media/private/", document_root=settings.MEDIA_ROOT / "private")
