import enum
from sqlalchemy import Column, ForeignKey, Integer, String, Enum, Boolean
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.user_role import userRole

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    personId = Column(Integer, ForeignKey("people.id"), nullable=True)
    hashed_password = Column(String, nullable=False)
    # role = Column(Enum(RoleEnum), default=RoleEnum.user, nullable=False)
    is_active = Column(Boolean, default=False, nullable=False)

    person = relationship("Person", foreign_keys=[personId])
    roles = relationship(
        "Role",
        secondary=userRole,
        back_populates="users",
        lazy="selectin"
    )


