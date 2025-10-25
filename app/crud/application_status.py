from fastapi import Depends
from sqlalchemy.orm import Session
from app.models.application_status import ApplicationStatus
from app import schemas

def create_application_status(db: Session, status_data: schemas.ApplicationStatusCreate, application_id: int):
    # Step 1: Find the latest active status
    previous_status = (
        db.query(ApplicationStatus)
        .filter(
            ApplicationStatus.applicationId == application_id,
            ApplicationStatus.endDate.is_(None)
        )
        .order_by(ApplicationStatus.startDate.desc())
        .first()
    )

    # Step 2: Auto-close the previous status
    if previous_status:
        previous_status.endDate = status_data.startDate
        db.add(previous_status)  # mark for update

    # Step 3: Create new status
    new_status = ApplicationStatus(**status_data.dict(), applicationId=application_id)
    db.add(new_status)
    db.commit()
    db.refresh(new_status)

    return new_status


def get_status_history(db: Session, application_id: int):
    return db.query(ApplicationStatus).filter(ApplicationStatus.applicationId == application_id).all()
