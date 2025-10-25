from fastapi import APIRouter, FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.models.application import Application
from app.database import Base, engine, get_db

router = APIRouter()

@router.post("/applications/{application_id}/status", response_model=schemas.ApplicationStatusResponse)
def add_application_status(application_id: int, status: schemas.ApplicationStatusCreate, db: Session = Depends(get_db)):
    return crud.create_application_status(db, status, application_id)


@router.get("/applications/{application_id}/status", response_model=List[schemas.ApplicationStatusResponse])
def get_application_status_history(application_id: int, db: Session = Depends(get_db)):
    return crud.get_status_history(db, application_id)