from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.database import Base


class APIKey(Base):
    __tablename__ = "api_keys"

    # UUID string as primary key — not an integer ID
    key = Column(String, primary_key=True, index=True)

    # Client identifier — who this key belongs to
    client_name = Column(String, nullable=False)

    # True = active, False = deactivated by admin
    is_active = Column(Boolean, default=True, nullable=False)

    # When this key was created
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    # One APIKey → many RequestLogs
    request_logs = relationship("RequestLog", back_populates="api_key_ref")