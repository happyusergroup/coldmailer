from app.core.smtp_client import SMTPClient
from app.core.crypto import decrypt
from app.core.crypto import encrypt
from app.models.smtp_account import SMTPAccount
from app.repositories.smtp_repository import SMTPRepository
from app.schemas.smtp_account import SMTPCreate


class SMTPService:
    def __init__(self, repository: SMTPRepository):
        self.repository = repository

    def create(self, data: SMTPCreate, user_id: int) -> SMTPAccount:
        smtp = SMTPAccount(
            user_id=user_id,
            name=data.name,
            provider="custom",
            host=data.host,
            port=data.port,
            username=data.username,
            password=encrypt(data.password),
            from_email=data.username,
            from_name=data.name,
            reply_to=data.username,
            use_ssl=data.use_ssl,
            use_tls=data.use_tls,
            daily_limit=data.daily_limit,
            hourly_limit=data.hourly_limit,
        )

        return self.repository.create(smtp)

    def get_all(self, user_id: int):
        return self.repository.get_all(user_id)

    def get_by_id(self, smtp_id: int):
        return self.repository.get_by_id(smtp_id)

    def test(self, smtp_id: int, user_id: int):
        smtp = self.repository.get_by_id(smtp_id)

        if smtp is None:
            raise ValueError("SMTP не найден")

        if smtp.user_id != user_id:
            raise ValueError("Нет доступа")

        password = decrypt(smtp.password)

        success, message = SMTPClient.test_connection(
            host=smtp.host,
            port=smtp.port,
            username=smtp.username,
            password=password,
            use_ssl=smtp.use_ssl,
            use_tls=smtp.use_tls,
        )

        return {
            "success": success,
            "message": message,
        }
