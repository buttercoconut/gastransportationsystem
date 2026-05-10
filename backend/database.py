"""Database setup using SQLAlchemy.

Creates a SQLite database by default but can be switched to PostgreSQL or
another supported DB by setting the `DATABASE_URL` environment variable.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import settings

# Create engine
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})

# Session local
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

# Dependency to get DB session
from fastapi import Depends


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Utility to create tables

def init_db():
    from . import models
    Base.metadata.create_all(bind=engine)
