from fastapi import FastAPI

from .database import Base, engine
from .routes import attendance, users

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Based Face Recognition Attendance System",
    description="FastAPI backend for face registration and attendance management",
    version="1.0.0"
)

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(attendance.router, prefix="/attendance", tags=["Attendance"])


@app.get("/")
def home():
    return {
        "message": "AI-Based Face Recognition Attendance System backend is running"
    }