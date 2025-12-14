from django.urls import path

from .views import TrackEmailOpenView

app_name = "emails"

urlpatterns = [
    # Email open tracking endpoint
    # URL: /api/emails/track/open/<uuid:tracking_id>.png
    path(
        "track/open/<uuid:tracking_id>.png",
        TrackEmailOpenView.as_view(),
        name="track_open",
    ),
]
