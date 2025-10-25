from pydantic import BaseModel, Field, validator
from datetime import date, datetime
from typing import List, Optional

from app.schemas.adherence import AdherenceBase
from app.schemas.adherence_question import AdherenceQuestionBase
from app.schemas.art_interruption import ARTInterruptionBase
from app.schemas.tb_history import TBHistoryBase
from app.schemas.test_monitoring import TestMonitoringBase
from app.schemas.treatment_history import TreatmentHistoryBase

# Base schema with common fields
class PatientBase(BaseModel):
    nationalId: Optional[str] = Field(None, max_length=20)
    firstname: Optional[str] = Field(None, max_length=50)
    lastname: Optional[str] = Field(None, max_length=50)
    ARTNumber: Optional[str] = Field(None, max_length=50)
    gender: Optional[int] = Field(None, ge=0, le=2)  # Assuming 0=Unknown, 1=Male, 2=Female
    dateOfBirth: Optional[date] = None
    age: Optional[int] = Field(None, ge=0, le=120)
    dateOfBirthEstimated: Optional[int] = Field(None, ge=0, le=1)  # 0=Exact, 1=Estimated
    dateStartedART: Optional[date] = None
    patientPregnant: Optional[int] = Field(None, ge=0, le=1)  # 0=No, 1=Yes
    pregnantDueDate: Optional[date] = None
    testMonitoring: Optional[List[TestMonitoringBase]] = None
    tbHistory: Optional[List[TBHistoryBase]] = None
    treatmentHistory: Optional[List[TreatmentHistoryBase]] = None
    art_interruption: Optional[List[ARTInterruptionBase]] = None
    adherence: Optional[List[AdherenceBase]] = None
    adherenceQuestions: Optional[AdherenceQuestionBase] = None

    class Config:
        from_attributes = True

# Schema for creating a new patient
class PatientCreate(PatientBase):
    pass

# Schema for updating a patient
class PatientUpdate(BaseModel):
    nationalId: Optional[str] = Field(None, max_length=20)
    firstname: Optional[str] = Field(None, max_length=50)
    lastname: Optional[str] = Field(None, max_length=50)
    ARTNumber: Optional[str] = Field(None, max_length=50)
    gender: Optional[str] = Field(None, ge=0, le=2)
    dateOfBirth: Optional[date] = None
    age: Optional[int] = Field(None, ge=0, le=120)
    dateOfBirthEstimated: Optional[int] = Field(None, ge=0, le=1)
    dateStartedART: Optional[date] = None
    patientPregnant: Optional[int] = Field(None, ge=0, le=1)   
    pregnantDueDate: Optional[date] = None

# Schema for response (includes all fields)
class PatientResponse(PatientBase):
    
    class Config:
        from_attributes = True

# Schema for listing patients (minimal fields)
class PatientList(BaseModel):
    id: int
    firstname: Optional[str]
    lastname: Optional[str]
    ARTNumber: Optional[str]
    age: Optional[int]
    dateCreated: datetime

    class Config:
        from_attributes = True