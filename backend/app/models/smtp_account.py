from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class SMTPAccount(Base):
    __tablename__ = "smtp_accounts"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    name: Mapped[str] = mapped_column(String(100))

    provider: Mapped[str] = mapped_column(
        String(50),
        default="custom",
    )

    host: Mapped[str] = mapped_column(String(255))

    port: Mapped[int] = mapped_column(Integer)

    username: Mapped[str] = mapped_column(String(255))

    password: Mapped[str] = mapped_column(String(500))

    from_email: Mapped[str] = mapped_column(String(255))

    from_name: Mapped[str] = mapped_column(String(255))

    reply_to: Mapped[str] = mapped_column(String(255))

    use_ssl: Mapped[bool] = mapped_column(Boolean, default=False)

    use_tls: Mapped[bool] = mapped_column(Boolean, default=True)

    daily_limit: Mapped[int] = mapped_column(Integer, default=200)

    hourly_limit: Mapped[int] = mapped_column(Integer, default=30)

    minute_limit: Mapped[int] = mapped_column(Integer, default=2)

    sent_today: Mapped[int] = mapped_column(Integer, default=0)

    sent_hour: Mapped[int] = mapped_column(Integer, default=0)

    sent_minute: Mapped[int] = mapped_column(Integer, default=0)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    last_check_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    last_error: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )
