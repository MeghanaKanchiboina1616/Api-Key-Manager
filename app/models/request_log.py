from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.database import Base


class RequestLog(Base):
    __tablename__ = "request_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)

    # Foreign key links back to api_keys.key
    api_key = Column(String, ForeignKey("api_keys.key"), nullable=False, index=True)

    # Timestamp of when this request hit the system
    timestamp = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    # Optional: what endpoint was hit
    endpoint = Column(String, nullable=True)

    # Relationship back to the APIKey model
    api_key_ref = relationship("APIKey", back_populates="request_logs")