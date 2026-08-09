from fastapi import APIRouter, Depends

from app.db.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.repositories.smtp_repository import SMTPRepository
from app.schemas.smtp_account import SMTPCreate, SMTPResponse
from app.services.smtp_service import SMTPService

router = APIRouter(
    prefix="/smtp",
    tags=["SMTP"],
)


@router.post("/", response_model=SMTPResponse)
def create_smtp(
    data: SMTPCreate,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db),
):
    repository = SMTPRepository(db)
    service = SMTPService(repository)

    return service.create(data, current_user.id)

@router.get("/", response_model=list[SMTPResponse])
def get_smtp_accounts(
    current_user: User = Depends(get_current_user),
    db=Depends(get_db),
):
    repository = SMTPRepository(db)
    service = SMTPService(repository)

    return service.get_all(current_user.id)

@router.post("/{smtp_id}/test")
def test_smtp(
    smtp_id: int,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db),
):
    repository = SMTPRepository(db)
    service = SMTPService(repository)

    return service.test(smtp_id, current_user.id)
