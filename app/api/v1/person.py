from fastapi import APIRouter
from typing import List
from fastapi.params import Depends
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import Base, engine, get_db

router = APIRouter()

@router.post("/", response_model=schemas.PersonResponse)
def create_person(person: schemas.PersonCreate, db: Session = Depends(get_db)):
    return crud.create_person(db=db, person=person)


@router.get("/", response_model=List[schemas.PersonResponse])
def list_people(db: Session = Depends(get_db)):
    return crud.get_people(db=db)