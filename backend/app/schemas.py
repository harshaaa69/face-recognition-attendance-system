from datetime import datetime

from pydantic import BaseModel


class UserResponse(BaseModel):
    id: int
    student_id: str
    full_name: str
    department: str
    face_image_path: str
    created_at: datetime

    class Config:
        from_attributes = True


class AttendanceResponse(BaseModel):
    id: int
    user_id: int
    attendance_date: str
    attendance_time: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class AttendanceWithUserResponse(BaseModel):
    id: int
    student_id: str
    full_name: str
    department: str
    attendance_date: str
    attendance_time: str
    status: str