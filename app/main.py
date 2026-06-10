from fastapi import FastAPI
from app.database import engine, Base

# These imports MUST be here before create_all
from app.models import APIKey, RequestLog

from app.routes import keys, logs

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Rate-Limited API Key Manager",
    description="Security gateway: generate keys, deactivate clients, track daily usage.",
    version="1.0.0"
)

app.include_router(keys.router)
app.include_router(logs.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}