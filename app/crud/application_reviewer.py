from sqlalchemy.orm import Session
from app.models.application_reviewer import ApplicationReviewer
from app import schemas

def create_assignment(db: Session, assignment: schemas.ApplicationReviewerCreate):
    db_assignment = ApplicationReviewer(**assignment.dict())
    db.add(db_assignment)
    db.commit()
    db.refresh(db_assignment)
    return db_assignment

def get_assignment(db: Session, assignment_id: int):
    return db.query(ApplicationReviewer).filter(ApplicationReviewer.id == assignment_id).first()

def get_assignments_for_application(db: Session, application_id: int):
    return db.query(ApplicationReviewer).filter(ApplicationReviewer.application_id == application_id).all()

def update_assignment(db: Session, assignment_id: int, update_data: schemas.ApplicationReviewerUpdate):
    db_assignment = get_assignment(db, assignment_id)
    if db_assignment:
        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(db_assignment, key, value)
        db.commit()
        db.refresh(db_assignment)
    return db_assignment

def delete_assignment(db: Session, assignment_id: int):
    db_assignment = get_assignment(db, assignment_id)
    if db_assignment:
        db.delete(db_assignment)
        db.commit()
    return db_assignment
