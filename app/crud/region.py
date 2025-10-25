from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import schemas, models
from app.database import get_db

def create_region(region: schemas.RegionCreate, db: Session = Depends(get_db)):
    db_region = models.Region(**region.dict())
    db.add(db_region)
    db.commit()
    db.refresh(db_region)
    return db_region

def get_regions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    regions = db.query(models.Region).offset(skip).limit(limit).all()
    return regions

def get_region(region_id: int, db: Session = Depends(get_db)):
    region = db.query(models.Region).filter(models.Region.id == region_id).first()
    if region is None:
        raise HTTPException(status_code=404, detail="Region not found")
    return region

def update_region(region_id: int, region_update: schemas.RegionUpdate, db: Session = Depends(get_db)):
    db_region = db.query(models.Region).filter(models.Region.id == region_id).first()
    if db_region is None:
        raise HTTPException(status_code=404, detail="Region not found")
    
    update_data = region_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_region, field, value)
    
    db.commit()
    db.refresh(db_region)
    return db_region

