# AI-Based Face Recognition Attendance System

A mini Artificial Intelligence application for automatic attendance marking using face recognition.

This project allows users to register student details with a face image and later mark attendance through camera-based face recognition. The system compares the captured face with registered face records and marks attendance automatically if a match is found.

---

## Project Overview

The AI-Based Face Recognition Attendance System is designed as a mini application that demonstrates the practical use of Artificial Intelligence and Computer Vision in attendance management.

The system uses OpenCV-based face detection and recognition to identify registered students and store attendance records in an SQLite database.

---

## Key Features

- Student registration with face image
- Camera-based attendance marking
- Face detection using OpenCV
- Face recognition using LBPH Face Recognizer
- FastAPI backend
- Streamlit frontend
- SQLite database storage
- Attendance record management
- Attendance CSV export
- Clean and professional dashboard UI

---

## Technology Stack

| Purpose | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend Framework | Streamlit |
| Database | SQLite |
| Face Detection | OpenCV Haar Cascade |
| Face Recognition | OpenCV LBPH |
| Data Handling | Pandas, NumPy |
| Server | Uvicorn |

---

## Project Structure

```text
face-recognition-attendance-system/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── attendance.py
│   │   │   └── users.py
│   │   │
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── face_utils.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   │
│   ├── registered_faces/
│   │   └── .gitkeep
│   │
│   ├── temp_attendance/
│   │   └── .gitkeep
│   │
│   ├── attendance.db
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
├── docs/
├── .gitignore
└── README.md
```

---

## Folder Explanation

### backend

Contains the FastAPI backend application.

### backend/app

Contains backend source code such as database connection, models, schemas, face recognition utilities and routes.

### backend/app/routes

Contains API route files.

- `users.py` handles student registration and student data.
- `attendance.py` handles face recognition attendance and attendance records.

### backend/registered_faces

Stores registered student face images.

### backend/temp_attendance

Stores temporary attendance capture images during recognition.

### backend/attendance.db

SQLite database file used to store registered students and attendance records.

### frontend

Contains the Streamlit frontend application.

### docs

Can be used to store project documents, screenshots, reports or presentation-related files.

---

## Application Workflow

```text
Step 1: Register Student
Student ID, Full Name, Department and Face Image are submitted.

Step 2: Store Face Data
The backend stores the student details in SQLite and saves the face image.

Step 3: Mark Attendance
The user opens the camera from the Streamlit app and captures a face image.

Step 4: Face Recognition
The backend compares the captured face with registered face images.

Step 5: Attendance Marking
If the face is recognized, attendance is marked as Present.

Step 6: View Records
Attendance records can be viewed and exported as a CSV file.
```

---

## Backend API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend running status |
| POST | `/users/register` | Register a student with face image |
| GET | `/users/` | Get all registered students |
| GET | `/users/{student_id}` | Get student details by student ID |
| POST | `/attendance/mark/{student_id}` | Manually mark attendance for testing |
| POST | `/attendance/recognize` | Recognize face and mark attendance |
| GET | `/attendance/` | Get all attendance records |

---

## How to Run the Project on macOS

These steps are for MacBook or any macOS system.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd face-recognition-attendance-system
```

If the repository is private, make sure GitHub authentication is configured before cloning.

---

### 2. Backend Setup on macOS

Go to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Backend will run at:

```text
http://127.0.0.1:8000
```

API documentation will be available at:

```text
http://127.0.0.1:8000/docs
```

---

### 3. Frontend Setup on macOS

Open a new terminal window.

Go to the frontend folder:

```bash
cd ../frontend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit frontend:

```bash
streamlit run app.py
```

Frontend will run at:

```text
http://localhost:8501
```

---

## How to Run the Project on Windows

These steps are for Windows laptops.

### 1. Clone the Repository

Open Command Prompt or PowerShell and run:

```bash
git clone <your-repository-url>
cd face-recognition-attendance-system
```

If the repository is private, make sure GitHub authentication is configured before cloning.

---

### 2. Backend Setup on Windows

Go to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Backend will run at:

```text
http://127.0.0.1:8000
```

API documentation will be available at:

```text
http://127.0.0.1:8000/docs
```

---

### 3. Frontend Setup on Windows

Open a new Command Prompt or PowerShell window.

Go to the frontend folder:

```bash
cd ..\frontend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit frontend:

```bash
streamlit run app.py
```

Frontend will run at:

```text
http://localhost:8501
```

---

## Running Order

Always run the project in this order:

```text
1. Start backend first
2. Start frontend second
3. Open Streamlit app
4. Register student
5. Mark attendance using camera
6. View attendance records
```

---

## Quick Run Commands

### Backend on macOS

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

### Frontend on macOS

```bash
cd frontend
source venv/bin/activate
streamlit run app.py
```

### Backend on Windows

```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

### Frontend on Windows

```bash
cd frontend
venv\Scripts\activate
streamlit run app.py
```

---

## Testing the Application

### Step 1: Register a Student

Go to the Streamlit app and open:

```text
Register Student
```

Enter:

```text
Student ID
Full Name
Department
Face Image
```

Upload a clear face image.

The uploaded image should have:

```text
Only one face
Front-facing face
Good lighting
No mask
No sunglasses
No blur
No group photo
```

---

### Step 2: Mark Attendance

Open:

```text
Mark Attendance
```

Use the camera to capture the student face.

Click:

```text
Recognize and Mark Attendance
```

If the face matches a registered student, attendance will be marked automatically.

---

### Step 3: View Students

Open:

```text
View Students
```

This page displays all registered students.

---

### Step 4: View Attendance

Open:

```text
View Attendance
```

This page displays all attendance records.

The attendance records can also be downloaded as a CSV file.

---

## Important Notes

- The student must be registered before attendance can be marked.
- Attendance is marked only once per student per day.
- The camera image should be clear for better recognition.
- The system uses OpenCV LBPH face recognition.
- Face recognition accuracy depends on image quality, lighting, and face angle.
- If recognition fails, try capturing a clearer front-facing image.
- For best results, register the student with a clear face image and mark attendance in similar lighting conditions.

---

## Database Details

The project uses SQLite.

Database file:

```text
backend/attendance.db
```

Main tables:

```text
users
attendance
```

The `users` table stores:

```text
Student ID
Full Name
Department
Face Image Path
Created Date
```

The `attendance` table stores:

```text
User ID
Attendance Date
Attendance Time
Status
Created Date
```

---

## Face Recognition Method

This project uses OpenCV LBPH Face Recognizer.

LBPH stands for:

```text
Local Binary Patterns Histograms
```

It works by analyzing facial texture patterns and comparing the captured face with registered face images.

The system uses:

```text
OpenCV Haar Cascade for face detection
OpenCV LBPH Face Recognizer for face recognition
```

---

## Recommended Python Version

Recommended Python version:

```text
Python 3.11
```

Python 3.11 is recommended because it provides better compatibility with OpenCV, FastAPI, Streamlit, and other project dependencies.

---

## Requirements

### Backend Requirements

```text
fastapi
uvicorn
sqlalchemy
pydantic
python-multipart
numpy
pandas
opencv-contrib-python
```

### Frontend Requirements

```text
streamlit
requests
pandas
pillow
```

---

## Git Ignore Recommendation

Even if the database and face folders are kept visible for project demonstration, it is recommended not to commit virtual environments and cache files.

Recommended `.gitignore`:

```gitignore
venv/
.venv/
__pycache__/
*.pyc

.DS_Store
.env

.vscode/
.idea/
```

If you want to avoid pushing generated database and uploaded images, you can also add:

```gitignore
backend/attendance.db
backend/registered_faces/*
!backend/registered_faces/.gitkeep
backend/temp_attendance/*
!backend/temp_attendance/.gitkeep
```

For this project, if you want `attendance.db`, `registered_faces`, and `temp_attendance` to remain visible in GitHub, do not add those lines.

---

## Common Issues and Fixes

### Backend is not running

If Streamlit shows backend connection error, start the backend first:

```bash
uvicorn app.main:app --reload
```

---

### Camera is not opening

Allow camera permission in the browser.

For Chrome:

```text
Click the camera icon near the address bar
Allow camera access
Refresh the page
```

---

### Face is not recognized

Try the following:

```text
Use better lighting
Capture front-facing image
Avoid side angle
Avoid blurry image
Register the student with a clearer face image
```

---

### OpenCV face module error

If this error appears:

```text
AttributeError: module 'cv2' has no attribute 'face'
```

Install OpenCV contrib package:

```bash
pip install opencv-contrib-python
```

---

### Port already in use

If port `8000` is already being used, run backend on another port:

```bash
uvicorn app.main:app --reload --port 8001
```

If you change the backend port, update the frontend API URL in `frontend/app.py`:

```python
API_BASE_URL = "http://127.0.0.1:8001"
```

---

## Project Status

Current version includes:

```text
Student registration
Face image storage
Camera-based attendance marking
Face recognition using OpenCV LBPH
SQLite database storage
Attendance dashboard
CSV export
Professional Streamlit UI
```

---

## Future Enhancements

Possible improvements:

```text
Admin login system
Live webcam recognition
Multiple face image registration per student
Attendance filtering by date
Department-wise attendance reports
PDF report generation
Student profile update and delete option
Dashboard analytics
Cloud deployment
```

---

## Conclusion

The AI-Based Face Recognition Attendance System is a practical mini application that demonstrates the use of Artificial Intelligence and Computer Vision for attendance management.

It replaces manual attendance with a smarter camera-based recognition system and stores attendance records in a structured database.