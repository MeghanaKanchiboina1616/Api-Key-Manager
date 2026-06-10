import uuid
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.api_key import APIKey
from app.schemas.api_key import APIKeyCreate


def generate_api_key(db: Session, data: APIKeyCreate) :
    token = uuid.uuid4().hex   
    new_key = APIKey(
        key=token,
        client_name=data.client_name,
        is_active=True
    )

    db.add(new_key)
    db.commit()
    db.refresh(new_key)
    return new_key


def deactivate_api_key(db: Session, key: str) -> Optional[APIKey]:
    stmt = select(APIKey).where(APIKey.key == key)
    result = db.execute(stmt).scalar_one_or_none()

    if result is None:
        return None

    result.is_active = False
    db.commit()
    db.refresh(result)
    return result


def get_all_keys(db: Session) -> List[APIKey]:
    stmt = select(APIKey).order_by(APIKey.created_at.desc())
    return db.execute(stmt).scalars().all()


def validate_key(db: Session, key: str) -> Optional[APIKey]:
    stmt = select(APIKey).where(APIKey.key == key, APIKey.is_active == True)
    return db.execute(stmt).scalar_one_or_none()