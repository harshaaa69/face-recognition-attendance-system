from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from ..database import get_db
from ..face_utils import validate_uploaded_face
from ..models import User
from ..schemas import UserResponse

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
FACE_DIR = BASE_DIR / "registered_faces"
FACE_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}


@router.post("/register", response_model=UserResponse)
def register_user(
    student_id: str = Form(...),
    full_name: str = Form(...),
    department: str = Form(...),
    face_image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(User.student_id == student_id).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Student ID already registered")

    file_extension = face_image.filename.split(".")[-1].lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG, and PNG image files are allowed"
        )

    safe_student_id = student_id.replace("/", "_").replace("\\", "_").replace(" ", "_")
    unique_file_name = f"{safe_student_id}_{uuid4().hex}.{file_extension}"
    file_path = FACE_DIR / unique_file_name

    with open(file_path, "wb") as file:
        file.write(face_image.file.read())

    validate_uploaded_face(str(file_path))

    new_user = User(
        student_id=student_id,
        full_name=full_name,
        department=department,
        face_image_path=str(file_path)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    return db.query(User).order_by(User.created_at.desc()).all()


@router.get("/{student_id}", response_model=UserResponse)
def get_user_by_student_id(
    student_id: str,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.student_id == student_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user