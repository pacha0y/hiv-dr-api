from fastapi import Depends
from sqlalchemy.orm import Session
from datetime import date, datetime
from app import schemas, models
from sqlalchemy import event, text

def create_application(db: Session, payload: schemas.ApplicationCreate):
    try:
        # 1. Create patient (if provided)
        db_patient = None
        if payload.patient:
            db_patient = models.Patient(**payload.patient.dict(
                exclude={"testMonitoring", "tbHistory", "treatmentHistory", "adherence", "adherenceQuestions"}
            ))
            db.add(db_patient)
            db.flush()  # ensures db_patient.id is available

        # 2. Create application from payload.application
        db_app = models.Application(**payload.dict(
            exclude={"patient"}
        ))
        if db_patient:
            db_app.patientId = db_patient.id
        db.add(db_app)
        db.flush()  # ensures db_app.id and db_app.applicationNumber are available

        # 3. Create testMonitoring records
        if payload.patient.testMonitoring:
            for tm in payload.patient.testMonitoring:
                db_tm = models.TestMonitoring(**tm.dict())
                db_tm.patientId = db_patient.id if db_patient else None
                db.add(db_tm)

        # 4. Create TB history records
        if payload.patient.tbHistory:
            for tb in payload.patient.tbHistory:
                db_tb = models.TBHistory(**tb.dict())
                db_tb.patientId = db_patient.id if db_patient else None
                db.add(db_tb)

        # 5. Create treatment history records
        if payload.patient.treatmentHistory:
            for th in payload.patient.treatmentHistory:
                db_th = models.TreatmentHistory(**th.dict())
                db_th.patientId = db_patient.id if db_patient else None
                db.add(db_th)

        if payload.patient.art_interruption:
            for ai in payload.patient.art_interruption:
                db_ai = models.ARTInterruption(**ai.dict())
                db_ai.patientId = db_patient.id if db_patient else None
                db.add(db_ai)

        # 6. Create adherence records
        if payload.patient.adherence:
            for adh in payload.patient.adherence:
                db_adh = models.Adherence(**adh.dict())
                db_adh.patientId = db_patient.id if db_patient else None
                db.add(db_adh)

        # 7. Create adherence questions (single object)
        if payload.patient.adherenceQuestions:
            db_aq = models.AdherenceQuestion(**payload.patient.adherenceQuestions.dict())
            db_aq.patientId = db_patient.id if db_patient else None
            db.add(db_aq)
        
        # 8. Create initial application status
        status_entry = models.ApplicationStatus(
            applicationId=db_app.id,
            status="new",
            startDate=datetime.utcnow(),
            creator="system"  # replace with actual user
        )
        db.add(status_entry)

        # 9. Commit everything at once
        db.commit()
        db.refresh(db_app)

        return db_app

    except Exception as e:
        db.rollback()
        raise


@event.listens_for(models.Application, "before_insert")
def generate_application_number(mapper, connection, target):
    # Get the current max applicationNumber
    result = connection.execute(
    text(
        'SELECT "applicationNumber" FROM "applications" '
        'WHERE "applicationNumber" IS NOT NULL '
        'ORDER BY id DESC LIMIT 1'
    )
).fetchone()

    if result and result[0]:
        # Extract numeric part
        last_num = int(result[0][1:])  # skip "P"
        new_num = last_num + 1
    else:
        new_num = 1

    # Format: P + 5-digit zero-padded
    target.applicationNumber = f"P{new_num:05d}"