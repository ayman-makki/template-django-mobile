"""URL configuration for notifications app."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .api import NotificationLogViewSet, PushTokenViewSet

router = DefaultRouter()
router.register(r"push-tokens", PushTokenViewSet, basename="push-token")
router.register(r"logs", NotificationLogViewSet, basename="notification-log")

urlpatterns = [
    path("", include(router.urls)),
]
