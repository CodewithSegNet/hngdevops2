"""Response schemas for the API."""

from pydantic import BaseModel


class MessageResponse(BaseModel):
    """Schema for simple message responses."""
    message: str


class ProfileResponse(BaseModel):
    """Schema for the /me endpoint profile response."""
    name: str
    email: str
    github: str
