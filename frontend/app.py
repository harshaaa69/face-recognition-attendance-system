import requests
import pandas as pd
import streamlit as st
from PIL import Image


API_BASE_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Face Recognition Attendance System",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background: linear-gradient(135deg, #f8fbff 0%, #eef5ff 45%, #f9fcff 100%);
            color: #0f172a;
        }

        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1260px;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        #MainMenu,
        footer {
            visibility: hidden;
        }

        button[kind="header"] {
            background: linear-gradient(135deg, #2563eb, #0284c7) !important;
            color: #ffffff !important;
            border-radius: 12px !important;
            border: none !important;
            box-shadow: 0 10px 24px rgba(37, 99, 235, 0.24) !important;
        }

        button[kind="header"] svg {
            color: #ffffff !important;
            fill: #ffffff !important;
        }

        section[data-testid="stSidebar"] {
            background:
                radial-gradient(circle at top left, rgba(37, 99, 235, 0.18), transparent 34%),
                linear-gradient(180deg, #f8fbff 0%, #eaf3ff 42%, #dbeafe 100%);
            border-right: 1px solid rgba(37, 99, 235, 0.16);
            box-shadow: 10px 0 38px rgba(37, 99, 235, 0.09);
        }

        section[data-testid="stSidebar"] > div {
            padding-top: 1.35rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }

        section[data-testid="stSidebar"] * {
            color: #0f172a !important;
        }

        .sidebar-brand {
            background:
                radial-gradient(circle at 88% 12%, rgba(255,255,255,0.24), transparent 30%),
                linear-gradient(145deg, #1d4ed8 0%, #2563eb 48%, #0284c7 100%);
            padding: 22px 18px;
            border-radius: 28px;
            margin-bottom: 24px;
            box-shadow: 0 24px 58px rgba(37, 99, 235, 0.28);
            border: 1px solid rgba(255,255,255,0.28);
        }

        .brand-pill {
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255,255,255,0.16);
            border: 1px solid rgba(255,255,255,0.24);
            padding: 7px 12px;
            border-radius: 999px;
            color: rgba(255,255,255,0.96) !important;
            font-size: 11px;
            font-weight: 900;
            letter-spacing: 0.6px;
            text-transform: uppercase;
            margin: 0 auto 16px auto;
            white-space: nowrap;
            width: fit-content;
        }

        .sidebar-brand-title {
            color: #ffffff !important;
            font-size: 22px;
            font-weight: 900;
            line-height: 1.1;
            margin-bottom: 10px;
            letter-spacing: -0.4px;
            white-space: nowrap;
        }

        .sidebar-brand-subtitle {
            color: rgba(255, 255, 255, 0.94) !important;
            font-size: 13px;
            font-weight: 650;
            line-height: 1.55;
            max-width: 220px;
        }

        .sidebar-label {
            color: #1e40af !important;
            font-size: 12px;
            font-weight: 900;
            text-transform: uppercase;
            letter-spacing: 1.2px;
            margin: 14px 0 13px 6px;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label {
            background:
                linear-gradient(135deg, rgba(255,255,255,0.92), rgba(248,251,255,0.82)) !important;
            border: 1px solid rgba(96, 165, 250, 0.30) !important;
            border-radius: 20px !important;
            padding: 14px 16px !important;
            margin-bottom: 10px !important;
            box-shadow: 0 12px 30px rgba(37, 99, 235, 0.08);
            transition: all 0.2s ease;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
            background: #ffffff !important;
            border-color: rgba(37, 99, 235, 0.55) !important;
            transform: translateX(4px);
            box-shadow: 0 18px 42px rgba(37, 99, 235, 0.17);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label p {
            font-weight: 900 !important;
            color: #0f172a !important;
            font-size: 15px !important;
            letter-spacing: -0.1px;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
            background: linear-gradient(135deg, #2563eb, #0284c7) !important;
            border-color: transparent !important;
            box-shadow: 0 18px 42px rgba(37, 99, 235, 0.26) !important;
            transform: translateX(4px);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p {
            color: #ffffff !important;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) div:first-child {
            border-color: rgba(255,255,255,0.9) !important;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) div:first-child div {
            background: #ffffff !important;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:not(:has(input:checked)) div:first-child {
            border-color: #ef4444 !important;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:not(:has(input:checked)) div:first-child div {
            background: #ef4444 !important;
        }

        section[data-testid="stSidebar"] hr {
            border: none !important;
            height: 1px !important;
            background: linear-gradient(90deg, transparent, rgba(37,99,235,0.32), transparent) !important;
            margin: 26px 0 !important;
        }

        .sidebar-tech-card {
            background:
                radial-gradient(circle at 100% 0%, rgba(59,130,246,0.15), transparent 38%),
                rgba(255, 255, 255, 0.9);
            border: 1px solid rgba(96, 165, 250, 0.30);
            border-radius: 26px;
            padding: 18px;
            box-shadow: 0 18px 42px rgba(37, 99, 235, 0.11);
        }

        .sidebar-tech-title {
            color: #1e3a8a !important;
            font-size: 15px;
            font-weight: 900;
            margin-bottom: 14px;
            letter-spacing: -0.1px;
        }

        .tech-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 9px;
        }

        .tech-chip {
            background: linear-gradient(135deg, #eff6ff, #dbeafe);
            color: #1d4ed8 !important;
            border: 1px solid #bfdbfe;
            border-radius: 14px;
            padding: 9px 7px;
            font-size: 11px;
            font-weight: 900;
            text-align: center;
            box-shadow: 0 8px 18px rgba(37,99,235,0.08);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .hero-card {
            background:
                radial-gradient(circle at 90% 10%, rgba(255,255,255,0.22), transparent 28%),
                linear-gradient(135deg, #1e3a8a 0%, #2563eb 48%, #38bdf8 100%);
            padding: 38px 42px;
            border-radius: 30px;
            color: white;
            box-shadow: 0 26px 72px rgba(37, 99, 235, 0.25);
            margin-bottom: 28px;
            position: relative;
            overflow: hidden;
        }

        .hero-card:after {
            content: "";
            position: absolute;
            width: 290px;
            height: 290px;
            background: rgba(255, 255, 255, 0.15);
            border-radius: 50%;
            right: -82px;
            top: -95px;
        }

        .hero-card:before {
            content: "";
            position: absolute;
            width: 130px;
            height: 130px;
            background: rgba(255, 255, 255, 0.08);
            border-radius: 50%;
            right: 120px;
            bottom: -52px;
        }

        .hero-title {
            font-size: 44px;
            font-weight: 900;
            margin-bottom: 14px;
            line-height: 1.1;
            letter-spacing: -0.7px;
            position: relative;
            z-index: 2;
            color: #ffffff !important;
        }

        .hero-subtitle {
            font-size: 17px;
            font-weight: 600;
            opacity: 0.96;
            max-width: 850px;
            line-height: 1.8;
            position: relative;
            z-index: 2;
            color: rgba(255,255,255,0.94) !important;
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 18px;
            margin-bottom: 30px;
        }

        .stat-card {
            background: rgba(255, 255, 255, 0.9);
            border: 1px solid rgba(148, 163, 184, 0.25);
            border-radius: 24px;
            padding: 24px;
            box-shadow: 0 18px 46px rgba(15, 23, 42, 0.07);
        }

        .stat-label {
            color: #64748b;
            font-size: 13px;
            font-weight: 900;
            text-transform: uppercase;
            letter-spacing: 0.6px;
        }

        .stat-value {
            color: #0f172a;
            font-size: 30px;
            font-weight: 900;
            margin-top: 10px;
        }

        .section-card {
            background: rgba(255, 255, 255, 0.95);
            border: 1px solid rgba(148, 163, 184, 0.28);
            border-radius: 28px;
            padding: 32px;
            box-shadow: 0 20px 58px rgba(15, 23, 42, 0.08);
            margin-top: 12px;
            margin-bottom: 26px;
        }

        .section-title {
            color: #0f172a;
            font-size: 28px;
            font-weight: 900;
            margin-bottom: 9px;
            letter-spacing: -0.3px;
        }

        .section-desc {
            color: #64748b;
            font-size: 15px;
            margin-bottom: 24px;
            line-height: 1.7;
            font-weight: 550;
        }

        .info-box {
            background: #eff6ff;
            border: 1px solid #bfdbfe;
            color: #1e40af;
            padding: 16px 18px;
            border-radius: 18px;
            margin-bottom: 2px;
            font-size: 14px;
            font-weight: 700;
        }

        .success-box {
            background: #ecfdf5;
            border: 1px solid #a7f3d0;
            color: #065f46;
            padding: 18px;
            border-radius: 18px;
            margin: 16px 0;
            font-weight: 750;
        }

        .result-card {
            background: #ffffff;
            border-radius: 24px;
            border: 1px solid rgba(148, 163, 184, 0.25);
            padding: 24px;
            box-shadow: 0 14px 38px rgba(15, 23, 42, 0.06);
        }

        div[data-testid="stTextInput"] label,
        div[data-testid="stFileUploader"] label,
        div[data-testid="stCameraInput"] label {
            color: #1f2937 !important;
            font-weight: 800 !important;
            font-size: 14px !important;
        }

        .stTextInput input {
            background: #ffffff !important;
            border: 1px solid #dbe3ef !important;
            color: #111827 !important;
            border-radius: 15px !important;
            height: 50px;
            padding-left: 16px !important;
            font-weight: 650;
            box-shadow: 0 7px 18px rgba(15, 23, 42, 0.03);
        }

        .stTextInput input:focus {
            border-color: #2563eb !important;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
        }

        div[data-testid="stFileUploader"] {
            background: transparent !important;
        }

        div[data-testid="stFileUploader"] section {
            background: #ffffff !important;
            border: 1.5px dashed #93c5fd !important;
            border-radius: 18px !important;
            padding: 18px !important;
            min-height: 112px !important;
            box-shadow: 0 9px 22px rgba(15, 23, 42, 0.035);
        }

        div[data-testid="stFileUploader"] section * {
            color: #334155 !important;
        }

        div[data-testid="stFileUploaderDropzoneInstructions"] {
            display: none !important;
            visibility: hidden !important;
            width: 0 !important;
            height: 0 !important;
            overflow: hidden !important;
        }

        div[data-testid="stFileUploader"] small {
            display: none !important;
            visibility: hidden !important;
        }

        div[data-testid="stFileUploader"] ul,
        div[data-testid="stFileUploader"] ol,
        div[data-testid="stFileUploader"] li {
            list-style-type: none !important;
            margin-left: 0 !important;
            padding-left: 0 !important;
        }

        div[data-testid="stFileUploader"] li::marker {
            content: "" !important;
            display: none !important;
        }

        div[data-testid="stFileUploader"] section button,
        div[data-testid="stFileUploader"] section button *,
        div[data-testid="stFileUploader"] [data-testid="baseButton-secondary"],
        div[data-testid="stFileUploader"] [data-testid="baseButton-secondary"] * {
            background: #eff6ff !important;
            color: #1d4ed8 !important;
            border: 1px solid #bfdbfe !important;
            border-radius: 12px !important;
            font-weight: 850 !important;
            box-shadow: none !important;
        }

        div[data-testid="stFileUploader"] section button:hover,
        div[data-testid="stFileUploader"] [data-testid="baseButton-secondary"]:hover {
            background: #dbeafe !important;
            color: #1e40af !important;
            border-color: #93c5fd !important;
            transform: none !important;
            box-shadow: none !important;
        }

        div[data-testid="stFileUploader"] svg {
            color: #2563eb !important;
            fill: #2563eb !important;
        }

        .upload-help {
            color: #64748b;
            font-size: 12px;
            font-weight: 750;
            margin-top: -14px;
            margin-left: 4px;
            margin-bottom: 16px;
        }

        div[data-testid="stCameraInput"] {
            background: #ffffff !important;
            border: 1.5px dashed #93c5fd !important;
            border-radius: 20px !important;
            padding: 18px !important;
            box-shadow: 0 9px 22px rgba(15, 23, 42, 0.035);
        }

        div[data-testid="stCameraInput"] video,
        div[data-testid="stCameraInput"] img {
            border-radius: 16px !important;
        }

        .camera-help {
            color: #64748b;
            font-size: 12px;
            font-weight: 750;
            margin-top: 8px;
            margin-bottom: 16px;
        }

        .stButton button,
        .stFormSubmitButton button,
        .stDownloadButton button,
        div[data-testid="stCameraInput"] button {
            background: linear-gradient(135deg, #2563eb, #0284c7) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 15px !important;
            padding: 12px 24px !important;
            font-weight: 850 !important;
            box-shadow: 0 14px 30px rgba(37, 99, 235, 0.25) !important;
            transition: all 0.2s ease !important;
        }

        .stButton button *,
        .stFormSubmitButton button *,
        .stDownloadButton button *,
        div[data-testid="stCameraInput"] button * {
            color: #ffffff !important;
        }

        .stButton button:hover,
        .stFormSubmitButton button:hover,
        .stDownloadButton button:hover,
        div[data-testid="stCameraInput"] button:hover {
            transform: translateY(-1px);
            box-shadow: 0 18px 38px rgba(37, 99, 235, 0.32) !important;
        }

        div[data-testid="stDataFrame"] {
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid rgba(148, 163, 184, 0.25);
        }

        [data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid rgba(148, 163, 184, 0.25);
            border-radius: 22px;
            padding: 20px;
            box-shadow: 0 14px 38px rgba(15, 23, 42, 0.06);
        }

        [data-testid="stMetricLabel"] {
            color: #64748b !important;
            font-weight: 800;
        }

        [data-testid="stMetricValue"] {
            color: #0f172a !important;
            font-weight: 900;
        }

        div[data-testid="stAlert"] {
            border-radius: 16px;
        }

        .footer-note {
            text-align: center;
            color: #64748b;
            font-size: 13px;
            margin-top: 35px;
            font-weight: 600;
        }

        @media screen and (max-width: 900px) {
            .hero-title {
                font-size: 32px;
            }

            .stats-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }

            .sidebar-brand-title {
                font-size: 20px;
                white-space: normal;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def get_dashboard_counts():
    total_students = 0
    total_attendance = 0

    try:
        users_response = requests.get(f"{API_BASE_URL}/users/", timeout=10)
        attendance_response = requests.get(f"{API_BASE_URL}/attendance/", timeout=10)

        if users_response.status_code == 200:
            total_students = len(users_response.json())

        if attendance_response.status_code == 200:
            total_attendance = len(attendance_response.json())

    except requests.exceptions.RequestException:
        pass

    return total_students, total_attendance


def render_hero():
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-title">AI-Based Face Recognition Attendance System</div>
            <div class="hero-subtitle">
                A smart mini application that uses computer vision to register students,
                recognize faces, and automatically mark attendance with structured records.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_stats():
    total_students, total_attendance = get_dashboard_counts()

    st.markdown(
        f"""
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Registered Students</div>
                <div class="stat-value">{total_students}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Attendance Records</div>
                <div class="stat-value">{total_attendance}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">AI Model</div>
                <div class="stat-value">LBPH</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Backend</div>
                <div class="stat-value">FastAPI</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def register_student():
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Register Student Face</div>
            <div class="section-desc">
                Add student details and upload one clear front-facing face image for recognition.
            </div>
            <div class="info-box">
                Use a clear image with only one face. Avoid group photos, blurred images, masks, and side angles.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("register_form"):
        col1, col2 = st.columns(2)

        with col1:
            student_id = st.text_input("Student ID", placeholder="Example: RB001")
            full_name = st.text_input("Full Name", placeholder="Example: Harsha P")

        with col2:
            department = st.text_input("Department", placeholder="Example: AI & ML")
            face_image = st.file_uploader(
                "Upload Clear Face Image",
                type=["jpg", "jpeg", "png"],
                key="register_uploader"
            )
            st.markdown(
                '<div class="upload-help">Supported formats: JPG, JPEG, PNG. Maximum file size: 20 MB.</div>',
                unsafe_allow_html=True
            )

        submitted = st.form_submit_button("Register Student")

    if submitted:
        if not student_id or not full_name or not department or face_image is None:
            st.error("Please fill all fields and upload a face image.")
            return

        if face_image.size > 20 * 1024 * 1024:
            st.error("Image size should be less than 20 MB.")
            return

        files = {
            "face_image": (
                face_image.name,
                face_image.getvalue(),
                face_image.type
            )
        }

        data = {
            "student_id": student_id.strip(),
            "full_name": full_name.strip(),
            "department": department.strip()
        }

        try:
            response = requests.post(
                f"{API_BASE_URL}/users/register",
                data=data,
                files=files,
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()
                st.success("Student registered successfully.")
                st.markdown(
                    f"""
                    <div class="success-box">
                        Student {result.get("full_name")} has been registered successfully
                        with Student ID {result.get("student_id")}.
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.error(response.json().get("detail", "Registration failed."))

        except requests.exceptions.RequestException:
            st.error("Backend server is not running. Please start FastAPI backend.")


def mark_attendance():
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Mark Attendance</div>
            <div class="section-desc">
                Capture a face image using the camera. The system will compare it with registered faces and mark attendance automatically.
            </div>
            <div class="info-box">
                Attendance can be marked only after the student is registered with a valid face image.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        attendance_image = st.camera_input("Capture Face Image for Attendance")
        st.markdown(
            '<div class="camera-help">Use a clear front-facing photo with good lighting.</div>',
            unsafe_allow_html=True
        )

        recognize_button = st.button("Recognize and Mark Attendance")

    with col2:
        if attendance_image is not None:
            image = Image.open(attendance_image)
            st.image(image, caption="Captured Attendance Image", use_container_width=True)
        else:
            st.markdown(
                """
                <div class="result-card">
                    <h4 style="color:#0f172a;margin-top:0;">Camera Preview</h4>
                    <p style="color:#64748b;margin-bottom:0;line-height:1.7;">
                        Open the camera and capture a clear front-facing face image.
                        The system will match it with registered student face records.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

    if recognize_button:
        if attendance_image is None:
            st.error("Please capture a face image using the camera.")
            return

        files = {
            "face_image": (
                "attendance_capture.jpg",
                attendance_image.getvalue(),
                "image/jpeg"
            )
        }

        try:
            response = requests.post(
                f"{API_BASE_URL}/attendance/recognize",
                files=files,
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()

                st.success(result.get("message", "Attendance marked successfully."))

                c1, c2, c3, c4 = st.columns(4)

                with c1:
                    st.metric("Student ID", result.get("student_id", "-"))

                with c2:
                    st.metric("Name", result.get("full_name", "-"))

                with c3:
                    st.metric("Department", result.get("department", "-"))

                with c4:
                    st.metric("Confidence", f"{result.get('confidence', 0)}%")

                st.markdown(
                    f"""
                    <div class="success-box">
                        Attendance marked for {result.get("full_name")} on
                        {result.get("attendance_date")} at {result.get("attendance_time")}.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:
                st.error(response.json().get("detail", "Face recognition failed."))

        except requests.exceptions.RequestException:
            st.error("Backend server is not running. Please start FastAPI backend.")


def view_students():
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Registered Students</div>
            <div class="section-desc">
                View all students registered in the system with their stored face records.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    try:
        response = requests.get(f"{API_BASE_URL}/users/", timeout=30)

        if response.status_code == 200:
            students = response.json()

            if not students:
                st.info("No students registered yet.")
                return

            df = pd.DataFrame(students)
            df = df[["student_id", "full_name", "department", "created_at"]]
            df.rename(
                columns={
                    "student_id": "Student ID",
                    "full_name": "Full Name",
                    "department": "Department",
                    "created_at": "Registered At"
                },
                inplace=True
            )

            st.dataframe(df, use_container_width=True, hide_index=True)

        else:
            st.error("Unable to fetch students.")

    except requests.exceptions.RequestException:
        st.error("Backend server is not running. Please start FastAPI backend.")


def view_attendance():
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Attendance Records</div>
            <div class="section-desc">
                View attendance history and export the records as a CSV report.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    try:
        response = requests.get(f"{API_BASE_URL}/attendance/", timeout=30)

        if response.status_code == 200:
            records = response.json()

            if not records:
                st.info("No attendance records found.")
                return

            df = pd.DataFrame(records)

            df.rename(
                columns={
                    "student_id": "Student ID",
                    "full_name": "Full Name",
                    "department": "Department",
                    "attendance_date": "Date",
                    "attendance_time": "Time",
                    "status": "Status"
                },
                inplace=True
            )

            st.dataframe(df, use_container_width=True, hide_index=True)

            csv_data = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Attendance CSV",
                data=csv_data,
                file_name="attendance_records.csv",
                mime="text/csv"
            )

        else:
            st.error("Unable to fetch attendance records.")

    except requests.exceptions.RequestException:
        st.error("Backend server is not running. Please start FastAPI backend.")


def main():
    load_css()

    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-brand">
                <div class="brand-pill">Computer Vision</div>
                <div class="sidebar-brand-title">Attendance AI</div>
                <div class="sidebar-brand-subtitle">
                    Smart face recognition attendance system.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown('<div class="sidebar-label">Navigation</div>', unsafe_allow_html=True)

        menu = st.radio(
            "Navigation",
            [
                "Register Student",
                "Mark Attendance",
                "View Students",
                "View Attendance"
            ],
            label_visibility="collapsed"
        )

        st.markdown("<hr>", unsafe_allow_html=True)

        st.markdown(
            """
            <div class="sidebar-tech-card">
                <div class="sidebar-tech-title">Technology Stack</div>
                <div class="tech-grid">
                    <div class="tech-chip">Python</div>
                    <div class="tech-chip">FastAPI</div>
                    <div class="tech-chip">SQLite</div>
                    <div class="tech-chip">OpenCV</div>
                    <div class="tech-chip">LBPH</div>
                    <div class="tech-chip">Streamlit</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    render_hero()
    render_stats()

    if menu == "Register Student":
        register_student()
    elif menu == "Mark Attendance":
        mark_attendance()
    elif menu == "View Students":
        view_students()
    elif menu == "View Attendance":
        view_attendance()

    st.markdown(
        """
        <div class="footer-note">
            AI-Based Face Recognition Attendance System | Mini Artificial Intelligence Application
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()