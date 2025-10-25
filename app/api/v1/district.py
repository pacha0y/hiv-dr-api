from fastapi import APIRouter
from typing import List
from fastapi.params import Depends
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import security
from app.database import Base, engine, get_db

router = APIRouter()

@router.post("/", response_model=schemas.DistrictResponse, dependencies=[Depends(security.get_current_user)])
def create_district(
    district: schemas.DistrictCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    return crud.create_district(db=db, district=district, current_user=current_user)

@router.get("/", response_model=List[schemas.DistrictResponse])
def list_districts(db: Session = Depends(get_db)):
    return crud.get_districts(db=db)

@router.get("/{district_id}", response_model=schemas.DistrictResponse)
def read_district(district_id: int, db: Session = Depends(get_db)):
    return crud.get_district(db=db, district_id=district_id)

@router.put(
    "/{district_id}", 
    response_model=schemas.DistrictResponse, 
    dependencies=[Depends(security.get_current_user)])
def update_district(
    district_id: int, 
    district: schemas.DistrictUpdate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(security.get_current_user)):
    return crud.update_district(db=db, district_id=district_id, district_update=district, current_user=current_user)

@router.get("/regions/{region_id}/districts/", response_model=List[schemas.DistrictResponse])
def list_districts_by_region(region_id: int, db: Session = Depends(get_db)):
    return crud.get_districts_by_region(db=db, region_id=region_id)

# @router.get("/{district_id}/facilities/", response_model=List[schemas.FacilityResponse])
# def list_facilities_by_district(district_id: int, db: Session = Depends(get_db)):
#     return crud.get_facilities_by_district(db=db, district_id=district_id)