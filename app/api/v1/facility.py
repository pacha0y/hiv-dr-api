from fastapi import APIRouter
from typing import List
from fastapi.params import Depends
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import security
from app.database import Base, engine, get_db

router = APIRouter()

@router.post("/", response_model=schemas.FacilityResponse, dependencies=[Depends(security.get_current_user)])
def create_facility(
    facility: schemas.FacilityCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    return crud.create_facility(db=db, facility=facility, current_user=current_user)

@router.get("/", response_model=List[schemas.FacilityResponse])
def list_facilities(
    skip: int = 0,
    limit: int = 100,
    district: str = None,
    zone: str = None,
    db: Session = Depends(get_db)
):
    return crud.get_facilities(db=db, skip=skip, limit=limit, district=district, zone=zone)

@router.get("/nearby/", response_model=List[schemas.FacilityResponse])
def list_nearby_facilities(
    latitude: float,
    longitude: float,
    radius_km: float = 10.0,
    db: Session = Depends(get_db)
):
    return crud.get_nearby_facilities(db=db, latitude=latitude, longitude=longitude, radius_km=radius_km)

@router.get("/{facility_id}", response_model=schemas.FacilityResponse)
def read_facility(facility_id: int, db: Session = Depends(get_db)):
    return crud.get_facility(db=db, facility_id=facility_id)

# @router.get("/code/{facility_code}", response_model=schemas.FacilityResponse)
# def read_facility_by_code(facility_code: str, db: Session = Depends(get_db)):
#     return crud.read_facility_by_code(db=db, facility_code=facility_code)

@router.put(
    "/{facility_id}",
    response_model=schemas.FacilityResponse,
    dependencies=[Depends(security.get_current_user)]
)
def update_facility(
    
    facility_id: int,
    facility: schemas.FacilityUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    return crud.update_facility(db=db, facility_id=facility_id, facility_update=facility)


# @router.get("/zones/{zone_id}/facilities/", response_model=List[schemas.FacilityResponse])
# def list_facilities_by_zone(zone_id: int, db: Session = Depends(get_db)):
#     return crud.get_facilities_by_zone(db=db, zone_id=zone_id)
# @router.get("/regions/{region_id}/facilities/", response_model=List[schemas.FacilityResponse])
# def list_facilities_by_region(region_id: int, db: Session = Depends(get_db)):
#     return crud.get_facilities_by_region(db=db, region_id=region_id)
# @router.get("/facilities/search/", response_model=List[schemas.FacilityResponse])
# def search_facilities(
#     name: str,
#     db: Session = Depends(get_db)
# ):
#     return crud.search_facilities(db=db, name=name)

