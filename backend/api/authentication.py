"""
Firebase Authentication Backend for Django REST Framework.

This module provides authentication using Firebase ID tokens.
Mobile clients authenticate with Firebase and send the ID token
to Django, which verifies it and creates/retrieves the corresponding user.
"""

import logging

from django.conf import settings
from django.contrib.auth import get_user_model
from firebase_admin import auth
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

logger = logging.getLogger(__name__)
User = get_user_model()


class FirebaseAuthentication(BaseAuthentication):
    """
    Firebase ID Token authentication for Django REST Framework.

    Clients should authenticate by passing the Firebase ID token in the
    "Authorization" HTTP header, prepended with the string "Bearer ".

    Example:
        Authorization: Bearer <firebase_id_token>
    """

    keyword = "Bearer"

    def authenticate(self, request):
        """
        Authenticate the request and return a tuple of (user, token_payload) or None.

        Returns None if no Firebase token is provided (allowing other authenticators to try).
        Raises AuthenticationFailed if the token is invalid.
        """
        auth_header = request.META.get("HTTP_AUTHORIZATION", "")

        if not auth_header:
            return None

        # Check if it starts with Bearer
        parts = auth_header.split()
        if len(parts) != 2 or parts[0] != self.keyword:
            return None

        id_token = parts[1]

        if not id_token:
            return None

        # Check if Firebase is configured
        if not getattr(settings, "FIREBASE_ENABLED", False):
            logger.warning("Firebase authentication attempted but Firebase is not configured")
            raise AuthenticationFailed("Firebase authentication is not configured")

        try:
            # Verify the Firebase ID token
            decoded_token = auth.verify_id_token(id_token)
            uid = decoded_token["uid"]
            email = decoded_token.get("email", "")
            email_verified = decoded_token.get("email_verified", False)
            name = decoded_token.get("name", "")
            picture = decoded_token.get("picture", "")

            # Get or create the Django user
            user, created = User.objects.get_or_create(
                firebase_uid=uid,
                defaults={
                    "username": uid,  # Use Firebase UID as username
                    "email": email,
                    "is_active": True,
                },
            )

            if created:
                logger.info(f"Created new user for Firebase UID: {uid}")
                # Set name from Firebase if available
                if name:
                    name_parts = name.split(" ", 1)
                    user.first_name = name_parts[0]
                    if len(name_parts) > 1:
                        user.last_name = name_parts[1]
                    user.save(update_fields=["first_name", "last_name"])
            else:
                # Update email if it changed in Firebase
                updated_fields = []
                if email and user.email != email:
                    user.email = email
                    updated_fields.append("email")

                if updated_fields:
                    user.save(update_fields=updated_fields)

            # Add extra info to the token payload for use in views
            decoded_token["email_verified"] = email_verified
            decoded_token["picture"] = picture

            return (user, decoded_token)

        except auth.ExpiredIdTokenError:
            logger.warning(f"Expired Firebase ID token")
            raise AuthenticationFailed("Firebase token has expired. Please refresh your token.")

        except auth.RevokedIdTokenError:
            logger.warning(f"Revoked Firebase ID token")
            raise AuthenticationFailed("Firebase token has been revoked. Please sign in again.")

        except auth.InvalidIdTokenError as e:
            logger.warning(f"Invalid Firebase ID token: {e}")
            raise AuthenticationFailed("Invalid Firebase token.")

        except auth.CertificateFetchError as e:
            logger.error(f"Failed to fetch Firebase certificates: {e}")
            raise AuthenticationFailed("Authentication service temporarily unavailable.")

        except Exception as e:
            logger.error(f"Firebase authentication error: {e}")
            raise AuthenticationFailed(f"Authentication failed: {str(e)}")

    def authenticate_header(self, request):
        """
        Return a string to be used as the value of the `WWW-Authenticate`
        header in a `401 Unauthenticated` response.
        """
        return self.keyword
