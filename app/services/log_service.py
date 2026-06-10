from datetime import datetime, timedelta, timezone
from typing import Optional, List

from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.models.request_log import RequestLog
from app.models.api_key import APIKey


def log_request(db: Session, key: str, endpoint: Optional[str] = None) -> RequestLog:
    log_entry = RequestLog(
        api_key=key,
        endpoint=endpoint,
        timestamp=datetime.now(timezone.utc)
    )

    db.add(log_entry)
    db.commit()
    db.refresh(log_entry)
    return log_entry


def get_usage_today(db: Session, key: str) -> Optional[dict]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)

    key_stmt = select(APIKey).where(APIKey.key == key)
    api_key_obj = db.execute(key_stmt).scalar_one_or_none()

    if api_key_obj is None:
        return None

    count_stmt = (
        select(func.count(RequestLog.id))
        .where(
            RequestLog.api_key == key,
            RequestLog.timestamp >= cutoff
        )
    )
    total = db.execute(count_stmt).scalar_one()

    return {
        "api_key": key,
        "client_name": api_key_obj.client_name,
        "total_requests_today": total
    }


def get_all_logs_for_key(db: Session, key: str) -> List[RequestLog]:
    stmt = (
        select(RequestLog)
        .where(RequestLog.api_key == key)
        .order_by(RequestLog.timestamp.desc())
    )
    return db.execute(stmt).scalars().all()