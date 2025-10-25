from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from sqlalchemy.orm import Session
import crudddd
from database import engine, get_db
import schemassss

app = FastAPI()

@app.post("/applications/{application_id}/status", response_model=schemassss.ApplicationStatus)
def add_application_status(application_id: int, status: schemassss.ApplicationStatusCreate, db: Session = Depends(get_db)):
    return crudddd.create_application_status(db, status, application_id)


@app.get("/applications/{application_id}/status", response_model=List[schemassss.ApplicationStatus])
def get_application_status_history(application_id: int, db: Session = Depends(get_db)):
    return crudddd.get_status_history(db, application_id)

@app.post("/applications/reviews", response_model=schemassss.ApplicationReviewerOut)
def create_assignment(assignment: schemassss.ApplicationReviewerCreate, db: Session = Depends(get_db)):
    return crudddd.create_assignment(db, assignment)

# @app.get("/application/{application_id}/review", response_model=list[schemas.ApplicationReviewerOut])
# def get_review_for_application(application_id: int, db: Session = Depends(get_db)):
#     return crud.get_review_for_application(db, application_id)

# @app.put("/{assignment_id}", response_model=schemas.ApplicationReviewerAssignmentOut)
# def update_assignment(assignment_id: int, update_data: schemas.ApplicationReviewerUpdate, db: Session = Depends(get_db)):
#     updated = crud.update_review(db, assignment_id, update_data)
#     if not updated:
#         raise HTTPException(status_code=404, detail="Review not found")
#     return updated

# @app.delete("/{assignment_id}")
# def delete_assignment(assignment_id: int, db: Session = Depends(get_db)):
#     deleted = crud.delete_review(db, assignment_id)
#     if not deleted:
#         raise HTTPException(status_code=404, detail="Review not found")
#     return {"ok": True}



