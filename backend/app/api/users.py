from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.user import (
    UserCreate,
    UserResponse,
    UserLogin,
    UserMe,
)
from app.services.user_service import UserService
from app.core.security import create_access_token
from app.core.dependencies import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.post(
    "/register",
    response_model=UserResponse,
)
def register(
    data: UserCreate,
    db: Session = Depends(get_db),
):
    service = UserService(
        UserRepository(db)
    )

    try:
        user = service.register(data)
        return user

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    service = UserService(
        UserRepository(db)
    )

    print("USERNAME:", form_data.username)
    print("PASSWORD:", form_data.password)

    user = service.authenticate_user(
        form_data.username,
        form_data.password,
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Неверный email или пароль",
        )

    token = create_access_token(
        str(user.id)
    )

    return {
        "access_token": token,
        "token_type": "bearer",
    }

@router.get(
    "/me",
    response_model=UserMe,
)
def get_me(
    current_user=Depends(get_current_user),
):
    return current_user
