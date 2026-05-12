from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=False)
    department = Column(String, nullable=False)
    face_image_path = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    attendance_records = relationship(
        "Attendance",
        back_populates="user",
        cascade="all, delete"
    )


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    attendance_date = Column(String, nullable=False)
    attendance_time = Column(String, nullable=False)
    status = Column(String, default="Present")
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="attendance_records")