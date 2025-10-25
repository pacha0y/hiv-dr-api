from sqlite3 import IntegrityError
from fastapi import FastAPI, HTTPException, Depends, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app import schemas, models
from app.database import get_db

def create_district(db: Session, district: schemas.DistrictCreate, current_user: models.User):
    db_district = models.District(
        **district.dict(),
        createdBy=current_user.id
    )
    db.add(db_district)
    try:
        db.commit()
        db.refresh(db_district)
        return db_district
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="District with this name already exists."
        )

def get_districts(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    districts = db.query(models.District).offset(skip).limit(limit).all()
    return districts

def get_district(district_id: int, db: Session = Depends(get_db)):
    district = db.query(models.District).filter(models.District.id == district_id).first()
    if district is None:
        raise HTTPException(status_code=404, detail="District not found")
    return district

def update_district(db: Session, district_id: int, district_update: schemas.DistrictUpdate, current_user: models.User):
    db_district = db.query(models.District).filter(models.District.id == district_id).first()
    if not db_district:
        return None
    
    for key, value in district_update.dict(exclude_unset=True).items():
        setattr(db_district, key, value)

    db_district.updatedBy = current_user.id
    # updatedAt is auto via onupdate=func.now() in the model

    db.commit()
    db.refresh(db_district)
    return db_district


def get_districts_by_region(region_id: int, db: Session = Depends(get_db)):
    districts = db.query(models.District).filter(models.District.regionId == region_id).all()
    if not districts:
        raise HTTPException(status_code=404, detail="No districts found for the specified region")
    return districts