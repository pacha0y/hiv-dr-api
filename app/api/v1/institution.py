from fastapi import APIRouter
from typing import List
from fastapi.params import Depends
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.database import Base, engine, get_db
from app.core import security

router = APIRouter()

@router.post("/", response_model=schemas.InstitutionResponse, dependencies=[Depends(security.get_current_user)])
def create_institution(
    institution: schemas.InstitutionCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(security.get_current_user)
):
    return crud.create_institution(db=db, institution=institution, current_user=current_user)

@router.get("/", response_model=List[schemas.InstitutionResponse])
def list_institutions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_institutions(skip=skip, limit=limit, db=db)

# @router.get("/{institution_id}", response_model=schemas.InstitutionResponse)
# def get_institution(institution_id: int, db: Session = Depends(get_db)):
#     return crud.get_institution(institution_id=institution_id, db=db)

# @router.put("/{institution_id}", response_model=schemas.InstitutionResponse)
# def update_institution(institution_id: int, institution_update: schemas.InstitutionUpdate, db: Session = Depends(get_db)):
#     return crud.update_institution(institution_id=institution_id, institution_update=institution_update, db=db)

# @router.delete("/{institution_id}", status_code=204)
# def delete_institution(institution_id: int, db: Session = Depends(get_db)):
#     crud.delete_institution(institution_id=institution_id, db=db)
#     return {"detail": "Institution deleted successfully"}

# Note: The delete endpoint returns a 204 No Content status code, indicating successful deletion without returning any content.