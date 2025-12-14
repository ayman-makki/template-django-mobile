import base64
import logging

from django.http import HttpResponse
from django.views import View

from .models import EmailLog

logger = logging.getLogger(__name__)

# 1x1 transparent PNG pixel (base64 encoded)
TRANSPARENT_PIXEL = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)


class TrackEmailOpenView(View):
    """
    View to track email opens via a 1x1 transparent pixel.

    When an email client loads this image, we log the open event.
    """

    def get(self, request, tracking_id):
        """Handle GET request for tracking pixel."""
        try:
            email_log = EmailLog.objects.get(tracking_id=tracking_id)
            email_log.mark_as_opened()
            logger.info(f"Email opened: {email_log.tracking_id} - {email_log.recipient_email}")
        except EmailLog.DoesNotExist:
            logger.warning(f"Tracking pixel requested for unknown ID: {tracking_id}")
        except Exception as e:
            logger.error(f"Error tracking email open: {e}")

        # Always return the transparent pixel, even if tracking fails
        response = HttpResponse(TRANSPARENT_PIXEL, content_type="image/png")
        # Prevent caching to ensure each open is tracked
        response["Cache-Control"] = "no-cache, no-store, must-revalidate"
        response["Pragma"] = "no-cache"
        response["Expires"] = "0"
        return response
