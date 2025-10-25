from datetime import date, datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, EmailStr
import enum
from app import schemas
from app.schemas.adherence import AdherenceCreate, AdherenceBase
from app.schemas.adherence_question import AdherenceQuestionCreate, AdherenceQuestionBase
from app.schemas.patient import PatientCreate, PatientBase
from app.schemas.tb_history import TBHistoryCreate, TBHistoryBase
from app.schemas.test_monitoring import TestMonitoringCreate, TestMonitoringBase
from app.schemas.treatment_history import TreatmentHistoryCreate, TreatmentHistoryBase

class Status(str, enum.Enum):
    NEW = "new"
    PENDING_REVIEW = "pending review"
    APPROVED = "approved"
    REJECTED = "rejected"
    SAMPLE_SENT = "sample_sent"
    RESULTS_RECEIVED = "results_received"
    RECOMMENDATIONS_MADE = "recommendations_made"

class ApplicationBase(BaseModel):
    id: int
    applicationDate: datetime
    patientId: int
    facilityId: int
    patient: Optional[PatientBase] = None

    class Config:
        from_attributes = True

class ApplicationCreate(ApplicationBase):

    class Config:
        populate_by_name = True


class ApplicationUpdate(ApplicationBase):
    class Config:
        populate_by_name = True

class ApplicationResponse(ApplicationBase):
    class Config:
        from_attributes = True