from fastapi import FastAPI
from database import Base, engine
from routes import nid
import models  # <-- Ensure this import is before create_all


# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fake NID API",
    description="API for Fake NID Service",
    version="1.0.0"
)

app.include_router(nid.router, prefix="/api")
