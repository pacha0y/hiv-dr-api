from fastapi import Depends
from sqlalchemy.orm import Session
from app.models.person import Person
from app import schemas


def create_person(db: Session, person: schemas.PersonCreate):
    db_person = Person(**person.dict())
    db.add(db_person)
    db.commit()
    db.refresh(db_person)
    return db_person

def get_people(db: Session):
    return db.query(Person).all()