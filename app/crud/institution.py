from sqlite3 import IntegrityError
from fastapi import FastAPI, HTTPException, Depends, Query, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from app import schemas, models
from app.database import get_db

def create_institution(institution: schemas.InstitutionCreate, db: Session = Depends(get_db), current_user: models.User = None):
    db_institution = models.Institution(**institution.dict(), createdBy=current_user.id)
    db.add(db_institution)
    try:
        db.commit()
        db.refresh(db_institution)
        return db_institution
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Institution with this name already exists."
        )
    
def get_institutions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    institutions = db.query(models.Institution).offset(skip).limit(limit).all()
    return institutions

# def get_institution(institution_id: int, db: Session = Depends(get_db)):
#     institution = db.query(models.Institution).filter(models.Institution.id == institution_id).first()
#     if institution is None:
#         raise HTTPException(status_code=404, detail="Institution not found")
#     return institution

# def update_institution(institution_id: int, institution_update: schemas.InstitutionUpdate, db: Session = Depends(get_db)):
#     db_institution = db.query(models.Institution).filter(models.Institution.id == institution_id).first()
#     if db_institution is None:
#         raise HTTPException(status_code=404, detail="Institution not found")
    
#     update_data = institution_update.dict(exclude_unset=True)
#     for key, value in update_data.items():
#         setattr(db_institution, key, value)
    
#     db.add(db_institution)
#     try:
#         db.commit()
#         db.refresh(db_institution)
#         return db_institution
#     except IntegrityError:
#         db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="Institution with this name already exists."
#         )
    
# def delete_institution(institution_id: int, db: Session = Depends(get_db)):
#     db_institution = db.query(models.Institution).filter(models.Institution.id == institution_id).first()
#     if db_institution is None:
#         raise HTTPException(status_code=404, detail="Institution not found")
    
#     db.delete(db_institution)
#     db.commit()
#     return {"detail": "Institution deleted successfully"}

