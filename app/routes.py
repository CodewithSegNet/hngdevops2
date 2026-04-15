"""API route definitions."""

from fastapi import APIRouter

from app.schemas import MessageResponse, ProfileResponse
from app.services import AppService

router = APIRouter()
service = AppService()


@router.get("/", response_model=MessageResponse, status_code=200)
async def root():
    """Root endpoint — confirms the API is running."""
    return service.get_root()


@router.get("/health", response_model=MessageResponse, status_code=200)
async def health():
    """Health-check endpoint."""
    return service.get_health()


@router.get("/me", response_model=ProfileResponse, status_code=200)
async def me():
    """Returns developer profile information."""
    return service.get_profile()
