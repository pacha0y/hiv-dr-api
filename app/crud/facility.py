from sqlite3 import IntegrityError
from fastapi import FastAPI, HTTPException, Depends, Query, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from app import schemas, models
from app.database import get_db


def create_facility(facility: schemas.FacilityCreate, db: Session = Depends(get_db), current_user: models.User = None):
    db_facility = models.Facility(**facility.dict(), createdBy=current_user.id)
    db.add(db_facility)
    try:
        db.commit()
        db.refresh(db_facility)
        return db_facility
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Facility with this name already exists."
        )

def get_facilities(
    skip: int = 0,
    limit: int = 100,
    district: Optional[str] = Query(None),
    zone: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(models.Facility).options(joinedload(models.Facility.district))
    
    if district:
        # query = query.filter(models.Facility.district.like(f"%{district}%"))
        query = query.join(models.District).filter(func.lower(models.District.name).like(f"%{district.lower()}%"))

    if zone:
        query = query.filter(models.Facility.zone.like(f"%{zone}%"))
    
    facilities = query.offset(skip).limit(limit).all()
    return facilities

def get_facility(facility_id: int, db: Session = Depends(get_db)):
    facility = db.query(models.Facility).filter(models.Facility.id == facility_id).first()
    if facility is None:
        raise HTTPException(status_code=404, detail="Facility not found")
    return facility

def read_facility_by_code(facility_code: str, db: Session = Depends(get_db)):
    facility = db.query(models.Facility).filter(models.Facility.code == facility_code).first()
    if facility is None:
        raise HTTPException(status_code=404, detail="Facility not found")
    return facility

def update_facility(facility_id: int, facility_update: schemas.FacilityUpdate, db: Session = Depends(get_db)):
    db_facility = db.query(models.Facility).filter(models.Facility.id == facility_id).first()
    if db_facility is None:
        raise HTTPException(status_code=404, detail="Facility not found")
    
    update_data = facility_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_facility, field, value)
    
    db.commit()
    db.refresh(db_facility)
    return db_facility

def delete_facility(facility_id: int, db: Session = Depends(get_db)):
    facility = db.query(models.Facility).filter(models.Facility.id == facility_id).first()
    if facility is None:
        raise HTTPException(status_code=404, detail="Facility not found")
    
    db.delete(facility)
    db.commit()
    return {"message": "Facility deleted successfully"}


def get_nearby_facilities(
    latitude: float = Query(..., description="Center latitude"),
    longitude: float = Query(..., description="Center longitude"),
    radius_km: float = Query(10, description="Radius in kilometers"),
    db: Session = Depends(get_db)
):
    # This would require geospatial extensions in your database
    # For MySQL, you might use ST_Distance_Sphere or implement in application logic
    facilities = db.query(models.Facility).all()
    
    # Simple filtering - in production, use database geospatial functions
    nearby_facilities = []
    for facility in facilities:
        if facility.LATITUDE and facility.LONGITUDE:
            try:
                lat = float(facility.LATITUDE)
                lon = float(facility.LONGITUDE)
                # Simple distance calculation (Haversine would be better)
                distance = ((lat - latitude) ** 2 + (lon - longitude) ** 2) ** 0.5
                if distance <= radius_km / 111:  # Rough approximation
                    nearby_facilities.append(facility)
            except ValueError:
                continue
    
    return nearby_facilities