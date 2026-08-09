from app.core.security import hash_password, verify_password
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register(self, data: UserCreate):
        existing = self.repository.get_by_email(data.email)

        if existing:
            raise ValueError("Пользователь уже существует")

        password_hash = hash_password(data.password)

        return self.repository.create(
            email=data.email,
            password_hash=password_hash,
        )
    def authenticate_user(self, email: str, password: str):
        user = self.repository.get_by_email(email)

        print("EMAIL:", email)
        print("USER:", user)

        if not user:
            print("USER NOT FOUND")
            return None

        print("HASH:", user.password_hash)

        result = verify_password(password, user.password_hash)
        print("VERIFY:", result)

        if not result:
            return None

        return user
