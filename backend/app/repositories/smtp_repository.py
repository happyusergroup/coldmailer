from sqlalchemy.orm import Session

from app.models.smtp_account import SMTPAccount


class SMTPRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, smtp: SMTPAccount) -> SMTPAccount:
        self.db.add(smtp)
        self.db.commit()
        self.db.refresh(smtp)
        return smtp

    def get_all(self, user_id: int):
        return (
            self.db.query(SMTPAccount)
            .filter(SMTPAccount.user_id == user_id)
            .order_by(SMTPAccount.id.desc())
            .all()
        )

    def get_by_id(self, smtp_id: int):
        return (
            self.db.query(SMTPAccount)
            .filter(SMTPAccount.id == smtp_id)
            .first()
        )

    def get_by_id(self, smtp_id: int):
        return (
            self.db.query(SMTPAccount)
            .filter(SMTPAccount.id == smtp_id)
            .first()
        )

    def update(self):
        self.db.commit()

    def delete(self, smtp: SMTPAccount):
        self.db.delete(smtp)
        self.db.commit()
