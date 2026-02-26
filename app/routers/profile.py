from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import Response

from app.models.user import User
from app.routers.deps import get_current_user
from app.schemas.user import UserOut
from app.services.pdf import generate_profile_pdf

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("/me", response_model=UserOut)
async def get_my_profile(
    current_user: Annotated[User, Depends(get_current_user)],
) -> UserOut:
    """Return the authenticated user's profile data as JSON."""
    return UserOut.model_validate(current_user)


@router.get("/me/pdf", response_class=Response)
async def download_profile_pdf(
    current_user: Annotated[User, Depends(get_current_user)],
) -> Response:
    """Download a PDF containing the authenticated user's profile data."""
    pdf_bytes = generate_profile_pdf(current_user)
    filename = f"profile_{current_user.id}_{current_user.surname.lower()}.pdf"
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
