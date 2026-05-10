"""Router for leak event endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from .. import models, schemas

router = APIRouter()

@router.post("/", response_model=schemas.LeakEventRead, status_code=status.HTTP_201_CREATED)
def create_leak(leak: schemas.LeakEventCreate, db: Session = Depends(get_db)):
    db_leak = models.LeakEvent(**leak.dict())
    db.add(db_leak)
    db.commit()
    db.refresh(db_leak)
    return db_leak

@router.get("/", response_model=List[schemas.LeakEventRead])
def read_leaks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    leaks = db.query(models.LeakEvent).offset(skip).limit(limit).all()
    return leaks

@router.get("/{leak_id}", response_model=schemas.LeakEventRead)
def read_leak(leak_id: int, db: Session = Depends(get_db)):
    leak = db.query(models.LeakEvent).filter(models.LeakEvent.id == leak_id).first()
    if leak is None:
        raise HTTPException(status_code=404, detail="Leak event not found")
    return leak

# Endpoint to resolve a leak
@router.patch("/{leak_id}/resolve", response_model=schemas.LeakEventRead)
def resolve_leak(leak_id: int, db: Session = Depends(get_db)):
    leak = db.query(models.LeakEvent).filter(models.LeakEvent.id == leak_id).first()
    if leak is None:
        raise HTTPException(status_code=404, detail="Leak event not found")
    leak.is_resolved = True
    db.commit()
    db.refresh(leak)
    return leak
