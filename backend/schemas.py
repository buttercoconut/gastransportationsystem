"""Pydantic schemas for request/response validation.
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

# Pipeline schemas
class PipelineBase(BaseModel):
    name: str = Field(..., example="North Line")
    length_km: float = Field(..., example=120.5)
    material: str = Field(..., example="steel")

class PipelineCreate(PipelineBase):
    pass

class PipelineRead(PipelineBase):
    id: int
    installed_date: datetime

    class Config:
        orm_mode = True

# LeakEvent schemas
class LeakEventBase(BaseModel):
    pipeline_id: int
    severity: str = Field(..., example="high")
    location: str = Field(..., example="34.0522,-118.2437")

class LeakEventCreate(LeakEventBase):
    pass

class LeakEventRead(LeakEventBase):
    id: int
    detected_at: datetime
    is_resolved: bool

    class Config:
        orm_mode = True

# Alert schemas
class AlertBase(BaseModel):
    leak_event_id: int
    message: str

class AlertCreate(AlertBase):
    pass

class AlertRead(AlertBase):
    id: int
    created_at: datetime
    resolved: bool

    class Config:
        orm_mode = True
