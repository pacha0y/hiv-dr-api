from sqlalchemy.orm import Session
from app import models, schemas
from app.core.security import get_password_hash

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_pw = get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        hashed_password=hashed_pw,
        is_active=user.is_active,
        personId=user.personId
    )
    if user.role_ids:
        roles = db.query(models.Role).filter(models.Role.id.in_(user.role_ids)).all()
        db_user.roles = roles
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

# def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
#     db_user = db.query(models.User).filter(models.User.id == user_id).first()
#     if not db_user:
#         return None
#     update_data = user_update.dict(exclude_unset=True)
#     if "password" in update_data:
#         update_data["hashed_password"] = get_password_hash(update_data.pop("password"))
#     if "role_ids" in update_data:
#         roles = db.query(models.Role).filter(models.Role.id.in_(update_data.pop("role_ids"))).all()
#         db_user.roles = roles
#     for key, value in update_data.items():
#         setattr(db_user, key, value)
#     db.add(db_user)
#     db.commit()
#     db.refresh(db_user)
#     return db_user
