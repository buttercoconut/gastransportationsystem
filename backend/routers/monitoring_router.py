"""Router for monitoring endpoints.

Currently provides a simple endpoint to fetch the latest alerts.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from .. import models, schemas

router = APIRouter()

@router.get("/alerts", response_model=List[schemas.AlertRead])
def get_alerts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    alerts = db.query(models.Alert).offset(skip).limit(limit).all()
    return alerts

# Additional monitoring endpoints (e.g., statistics) can be added here
