from fastapi import APIRouter
from typing import List
from fastapi.params import Depends
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import security
from app.database import Base, engine, get_db

router = APIRouter()

@router.post(
    "/",
    response_model=schemas.RegionResponse,
    dependencies=[Depends(security.get_current_user)]
)
def create_region(
    region: schemas.RegionCreate,
    db: Session = Depends(get_db)
):
    return crud.create_region(db=db, region=region)


@router.get("/", response_model=List[schemas.RegionResponse])
def list_regions(db: Session = Depends(get_db)):
    return crud.get_regions(db=db)

@router.get("/{region_id}", response_model=schemas.RegionResponse)
def read_region(region_id: int, db: Session = Depends(get_db)):
    return crud.get_region(db=db, region_id=region_id)

@router.put("/{region_id}", response_model=schemas.RegionResponse, dependencies=[Depends(security.get_current_user)])
def update_region(region_id: int, region: schemas.RegionUpdate, db: Session = Depends(get_db)):
    return crud.update_region(db=db, region_id=region_id, region_update=region)