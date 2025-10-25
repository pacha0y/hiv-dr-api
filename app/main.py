
# # ---------------- Assignments ---------------- #

# @app.post("/applications/reviews", response_model=schemas.ApplicationReviewerResponse)
# def create_assignment(assignment: schemas.ApplicationReviewerCreate, db: Session = Depends(get_db)):
#     return crud.create_assignment(db, assignment)

from fastapi import Depends, FastAPI
from app.core import security
from app.config import settings
from app.database import Base, engine
from app.api.v1 import application, application_status, user, auth, person, region, district, facility, institution, role
from fastapi.middleware.cors import CORSMiddleware

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

# Allow requests from your frontend
origins = [
    "http://localhost:3000",  # frontend origin
    # "https://your-production-frontend.com", # later for production
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # allowed origins
    allow_credentials=True,
    allow_methods=["*"],         # allow all HTTP methods
    allow_headers=["*"],         # allow all headers
)

# Include Routers
app.include_router(
    auth.router, 
    prefix=f"{settings.API_V1_STR}/auth", 
    tags=["auth"]
)
app.include_router(user.router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(application.router, prefix=f"{settings.API_V1_STR}/applications", tags=["applications"],dependencies=[Depends(security.get_current_user)])
app.include_router(application_status.router, prefix=f"{settings.API_V1_STR}/application-status", tags=["application-status"],dependencies=[Depends(security.get_current_user)])
app.include_router(person.router, prefix=f"{settings.API_V1_STR}/people", tags=["people"]) # ,dependencies=[Depends(security.get_current_user)])
app.include_router(region.router, prefix=f"{settings.API_V1_STR}/regions", tags=["regions"])
app.include_router(district.router, prefix=f"{settings.API_V1_STR}/districts", tags=["districts"])
app.include_router(facility.router, prefix=f"{settings.API_V1_STR}/facilities", tags=["facilities"])
app.include_router(institution.router, prefix=f"{settings.API_V1_STR}/institutions", tags=["institutions"])
app.include_router(role.router, prefix=f"{settings.API_V1_STR}/roles", tags=["roles"])
# app.include_router(patient.router, prefix=f"{settings.API_V1_STR}/patients", tags
# app.include_router(assignment.router, prefix=f"{settings.API_V1_STR}/assignments", tags=["assignments"])
