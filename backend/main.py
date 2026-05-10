"""FastAPI application entry point for the Gas Transportation System backend.

This module sets up the FastAPI app, includes routers, and configures the database
connection.  It is intentionally lightweight so that the rest of the code can be
tested in isolation.
"""

from fastapi import FastAPI
from .config import settings
from .database import init_db
from .routers import gas_router, leak_router, monitoring_router

app = FastAPI(
    title="Gas Transportation System API",
    description="API for monitoring gas pipelines, detecting leaks, and managing alerts.",
    version="1.0.0",
)

# Initialise database (creates tables if they don't exist)
init_db()

# Include routers
app.include_router(gas_router, prefix="/gas", tags=["gas"])
app.include_router(leak_router, prefix="/leak", tags=["leak"])
app.include_router(monitoring_router, prefix="/monitoring", tags=["monitoring"])

# Health check endpoint
@app.get("/health", summary="Health check", tags=["health"])
async def health_check():
    return {"status": "ok"}
