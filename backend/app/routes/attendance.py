from datetime import datetime
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from ..database import get_db
from ..face_utils import recognize_face_from_image
from ..models import Attendance, User
from ..schemas import AttendanceResponse, AttendanceWithUserResponse

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
TEMP_DIR = BASE_DIR / "temp_attendance"
TEMP_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}


@router.post("/mark/{student_id}", response_model=AttendanceResponse)
def mark_attendance_manually(
    student_id: str,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.student_id == student_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return create_attendance_record(user, db)


@router.post("/recognize")
def recognize_and_mark_attendance(
    face_image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_extension = face_image.filename.split(".")[-1].lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG, and PNG image files are allowed"
        )

    temp_file_name = f"attendance_{uuid4().hex}.{file_extension}"
    temp_file_path = TEMP_DIR / temp_file_name

    with open(temp_file_path, "wb") as file:
        file.write(face_image.file.read())

    users = db.query(User).all()

    if not users:
        raise HTTPException(
            status_code=404,
            detail="No registered users found"
        )

    result = recognize_face_from_image(str(temp_file_path), users)

    if not result["matched"]:
        temp_file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=404,
            detail="Face not recognized. Attendance not marked"
        )

    matched_user = result["user"]

    attendance_record = create_attendance_record(matched_user, db)

    temp_file_path.unlink(missing_ok=True)

    return {
        "message": "Attendance marked successfully",
        "student_id": matched_user.student_id,
        "full_name": matched_user.full_name,
        "department": matched_user.department,
        "attendance_date": attendance_record.attendance_date,
        "attendance_time": attendance_record.attendance_time,
        "status": attendance_record.status,
        "confidence": result["confidence"]
    }


@router.get("/", response_model=list[AttendanceWithUserResponse])
def get_attendance_records(db: Session = Depends(get_db)):
    records = (
        db.query(Attendance, User)
        .join(User, Attendance.user_id == User.id)
        .order_by(Attendance.created_at.desc())
        .all()
    )

    attendance_data = []

    for attendance, user in records:
        attendance_data.append(
            AttendanceWithUserResponse(
                id=attendance.id,
                student_id=user.student_id,
                full_name=user.full_name,
                department=user.department,
                attendance_date=attendance.attendance_date,
                attendance_time=attendance.attendance_time,
                status=attendance.status
            )
        )

    return attendance_data


def create_attendance_record(user: User, db: Session):
    now = datetime.now()
    attendance_date = now.strftime("%Y-%m-%d")
    attendance_time = now.strftime("%H:%M:%S")

    existing_record = (
        db.query(Attendance)
        .filter(
            Attendance.user_id == user.id,
            Attendance.attendance_date == attendance_date
        )
        .first()
    )

    if existing_record:
        raise HTTPException(
            status_code=400,
            detail="Attendance already marked for today"
        )

    new_record = Attendance(
        user_id=user.id,
        attendance_date=attendance_date,
        attendance_time=attendance_time,
        status="Present"
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return new_record