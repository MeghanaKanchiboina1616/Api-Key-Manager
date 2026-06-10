from typing import Optional
from pydantic import BaseModel
from datetime import datetime


class APIKeyCreate(BaseModel):
    client_name: str


class APIKeyResponse(BaseModel):
    key: str
    client_name: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class APIKeyDeactivate(BaseModel):
    key: str

