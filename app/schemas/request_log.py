from typing import Optional
from pydantic import BaseModel
from datetime import datetime


class RequestLogResponse(BaseModel):
    id: int
    api_key: str
    timestamp: datetime
    

    model_config = {"from_attributes": True}


class UsageSummary(BaseModel):
    api_key: str
    client_name: str
    total_requests_today: int









