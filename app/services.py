"""Service layer — business logic lives here."""

from app.schemas import MessageResponse, ProfileResponse


class AppService:
    """Service containing business logic for all endpoints."""

    @staticmethod
    def get_root() -> MessageResponse:
        """Return the root status message."""
        return MessageResponse(message="API is running")

    @staticmethod
    def get_health() -> MessageResponse:
        """Return a health-check message."""
        return MessageResponse(message="healthy")

    @staticmethod
    def get_profile() -> ProfileResponse:
        """Return developer profile information."""
        return ProfileResponse(
            name="Olusegun Emmanuel",
            email="eeomo007@gmail.com",
            github="https://github.com/CodewithSegNet",
        )
