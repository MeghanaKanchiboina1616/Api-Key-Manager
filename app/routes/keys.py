from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.api_key import APIKeyCreate, APIKeyResponse, APIKeyDeactivate
from app.services import key_service

router = APIRouter(prefix="/keys", tags=["API Keys"])


@router.post("/generate", response_model=APIKeyResponse, status_code=201)
def generate_key(data: APIKeyCreate, db: Session = Depends(get_db)):
    new_key = key_service.generate_api_key(db, data)
    return new_key


@router.patch("/deactivate", response_model=APIKeyResponse)
def deactivate_key(data: APIKeyDeactivate, db: Session = Depends(get_db)):
    updated_key = key_service.deactivate_api_key(db, data.key)
    if updated_key is None:
        raise HTTPException(status_code=404, detail="API key not found")
    return updated_key


@router.get("/all", response_model=List[APIKeyResponse])
def list_all_keys(db: Session = Depends(get_db)):
    return key_service.get_all_keys(db)