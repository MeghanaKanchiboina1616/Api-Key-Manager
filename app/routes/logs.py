from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.request_log import RequestLogResponse, UsageSummary
from app.services import key_service, log_service

router = APIRouter(prefix="/logs", tags=["Request Logs"])


@router.post("/record", response_model=RequestLogResponse, status_code=201)
def record_request(key: str, endpoint: Optional[str] = None, db: Session = Depends(get_db)):
    valid_key = key_service.validate_key(db, key)
    if valid_key is None:
        raise HTTPException(
            status_code=403,
            detail="Invalid or inactive API key"
        )

    log_entry = log_service.log_request(db, key, endpoint)
    return log_entry


@router.get("/usage/{key}", response_model=UsageSummary)
def get_usage(key: str, db: Session = Depends(get_db)):
    usage = log_service.get_usage_today(db, key)
    if usage is None:
        raise HTTPException(status_code=404, detail="API key not found")
    return usage


@router.get("/history/{key}", response_model=List[RequestLogResponse])
def get_history(key: str, db: Session = Depends(get_db)):
    logs = log_service.get_all_logs_for_key(db, key)
    return logs