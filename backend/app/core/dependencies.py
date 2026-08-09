from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError

from app.core.security import decode_access_token
from app.repositories.user_repository import UserRepository
from app.db.database import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db=Depends(get_db),
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Не удалось проверить пользователя",
    )

    payload = decode_access_token(token)

    print("TOKEN PAYLOAD:", payload)

    if payload is None:
        raise credentials_exception

    user_id = payload.get("sub")

    print("USER ID:", user_id)

    if user_id is None:
        raise credentials_exception

    repo = UserRepository(db)

    user = repo.get_by_id(int(user_id))

    print("USER:", user)

    if user is None:
        raise credentials_exception

    return user
