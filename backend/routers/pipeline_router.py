"""Router for pipeline related endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from .. import models, schemas

router = APIRouter()

@router.post("/", response_model=schemas.PipelineRead, status_code=status.HTTP_201_CREATED)
def create_pipeline(pipeline: schemas.PipelineCreate, db: Session = Depends(get_db)):
    db_pipeline = models.Pipeline(**pipeline.dict())
    db.add(db_pipeline)
    db.commit()
    db.refresh(db_pipeline)
    return db_pipeline

@router.get("/", response_model=List[schemas.PipelineRead])
def read_pipelines(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    pipelines = db.query(models.Pipeline).offset(skip).limit(limit).all()
    return pipelines

@router.get("/{pipeline_id}", response_model=schemas.PipelineRead)
def read_pipeline(pipeline_id: int, db: Session = Depends(get_db)):
    pipeline = db.query(models.Pipeline).filter(models.Pipeline.id == pipeline_id).first()
    if pipeline is None:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    return pipeline

# Additional endpoints (update, delete) can be added here
