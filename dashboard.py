import streamlit as st
import pandas as pd
import numpy as np
import soundfile as sf
import cv2
import os
from datetime import datetime
from io import BytesIO
from streamlit_mic_recorder import mic_recorder

st.set_page_config(
    page_title="EduSense AI | Classroom Intelligence",
    page_icon="🎓",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #080f20;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #101a30;
}
h1, h2, h3, p, label {
    color: #f1f5f9 !important;
}
.metric-card {
    background: #14213a;
    border: 1px solid #263957;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 12px;
}
.metric-label {
    color: #9aabc5;
    font-size: 13px;
}
.metric-value {
    color: #42e69b;
    font-size: 30px;
    font-weight: bold;
}
.panel {
    background: #111d33;
    border: 1px solid #263957;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 14px;
}
.small-text {
    color: #9aabc5;
    font-size: 13px;
}
div.stButton > button {
    border-radius: 8px;
    background: #2358d8;
    color: white;
    border: none;
}
</style>
""", unsafe_allow_html=True)


# ---------- DATA ----------
CSV_FILE = "attendance.csv"


def load_attendance():
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE)

    return pd.DataFrame(
        columns=["Student", "Date", "Time", "Status"]
    )


def analyze_audio(audio_bytes):
    """Return audio metrics from a WAV recording."""

    audio, sr = sf.read(BytesIO(audio_bytes))

    if audio.ndim > 1:
        audio = audio.mean(axis=1)

    if len(audio) == 0:
        return 0.0, 0

    audio = np.asarray(audio, dtype=np.float32)

    volume = float(np.sqrt(np.mean(audio ** 2)))

    frame_size = max(1, int(sr * 0.5))
    levels = []

    for start in range(0, len(audio), frame_size):
        frame = audio[start:start + frame_size]

        if len(frame):
            levels.append(
                float(np.sqrt(np.mean(frame ** 2)))
            )

    activity = 0

    if levels:
        threshold = max(0.01, volume * 0.5)

        activity = round(
            sum(level > threshold for level in levels)
            / len(levels) * 100
        )

    return volume, activity


attendance = load_attendance()

today = datetime.now().strftime("%Y-%m-%d")

today_data = (
    attendance[attendance["Date"].astype(str) == today]
    if not attendance.empty else attendance
)

present = (
    today_data[today_data["Status"] == "Present"]["Student"].nunique()
    if not today_data.empty else 0
)


# ---------- SIDEBAR ----------
with st.sidebar:

    st.markdown("# 🎓 EduSense AI")
    st.caption("CLASSROOM INTELLIGENCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Live Dashboard",
            "Attendance",
            "Analytics",
            "Teacher Profile"
        ]
    )

    st.divider()

    st.markdown("### 🟢 SESSION STATUS")
    st.success("Dashboard Active")

    total_students = st.number_input(
        "Total students",
        min_value=1,
        value=10
    )

    st.caption(
        "Multimodal Attendance & Engagement Agent"
    )


# ---------- HEADER ----------
st.markdown(
    "<h1>Multimodal Attendance & Engagement Agent</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='color:#9aabc5'>"
    "Classroom monitoring • Attendance • Audio • Analytics"
    "</p>",
    unsafe_allow_html=True
)

st.divider()


# ---------- ATTENDANCE PAGE ----------
if page == "Attendance":

    st.header("📋 Attendance Management")

    with st.form("attendance_form"):

        name = st.text_input("Student name")

        submitted = st.form_submit_button("Mark Present")

        if submitted:

            if name.strip():

                new_row = pd.DataFrame([{
                    "Student": name.strip(),
                    "Date": today,
                    "Time": datetime.now().strftime("%H:%M:%S"),
                    "Status": "Present"
                }])

                attendance = pd.concat(
                    [load_attendance(), new_row],
                    ignore_index=True
                )

                attendance.to_csv(CSV_FILE, index=False)

                st.success(name + " marked present!")

                st.rerun()

            else:
                st.warning("Enter a student name.")

    st.subheader("Attendance Records")

    st.dataframe(
        load_attendance(),
        use_container_width=True
    )

    st.download_button(
        "Download Attendance CSV",
        load_attendance().to_csv(index=False),
        "attendance_report.csv",
        "text/csv"
    )


# ---------- ANALYTICS PAGE ----------
elif page == "Analytics":

    st.header("📊 Student Session Analytics")

    data = load_attendance()

    if not data.empty:

        summary = data.groupby("Student").agg(
            Present_Days=("Status", lambda x: (x == "Present").sum()),
            Total_Records=("Status", "count")
        ).reset_index()

        st.dataframe(
            summary,
            use_container_width=True
        )

        st.bar_chart(
            summary.set_index("Student")["Present_Days"]
        )

    else:
        st.info(
            "No attendance records yet. Add students from Attendance."
        )


# ---------- TEACHER PROFILE ----------
elif page == "Teacher Profile":

    st.header("👩‍🏫 Teacher Profile")

    st.caption("Classroom performance overview")

    st.info(
        "This prototype currently generates session-level metrics. "
        "Historical teacher effectiveness data is not yet available."
    )

    st.subheader("Teaching Recommendations")

    st.write("• Include interactive activities during low activity periods.")
    st.write("• Encourage classroom discussions.")
    st.write("• Review attendance trends regularly.")


# ---------- LIVE DASHBOARD ----------
else:

    st.markdown("### 🟢 LIVE CLASSROOM OVERVIEW")

    c1, c2, c3, c4 = st.columns(4)

    c1.markdown(
        f"<div class='metric-card'>"
        f"<div class='metric-label'>STUDENTS PRESENT</div>"
        f"<div class='metric-value'>{present}</div>"
        f"</div>",
        unsafe_allow_html=True
    )

    c2.markdown(
        f"<div class='metric-card'>"
        f"<div class='metric-label'>TOTAL STUDENTS</div>"
        f"<div class='metric-value'>{total_students}</div>"
        f"</div>",
        unsafe_allow_html=True
    )

    attendance_score = min(
        100,
        round(present / total_students * 100)
    )

    c3.markdown(
        f"<div class='metric-card'>"
        f"<div class='metric-label'>ATTENDANCE</div>"
        f"<div class='metric-value'>{attendance_score}%</div>"
        f"</div>",
        unsafe_allow_html=True
    )

    c4.markdown(
        "<div class='metric-card'>"
        "<div class='metric-label'>SYSTEM</div>"
        "<div class='metric-value'>ACTIVE</div>"
        "</div>",
        unsafe_allow_html=True
    )


    # ---------- CLASSROOM MONITOR ----------
    left, right = st.columns([2.2, 1])

    with left:

        st.markdown(
            "<div class='panel'>",
            unsafe_allow_html=True
        )

        st.subheader("📷 Classroom Vision Monitor")

        photo = st.camera_input(
            "Capture classroom image"
        )

        face_count = 0

        if photo is not None:

            image = cv2.imdecode(
                np.frombuffer(
                    photo.getvalue(),
                    np.uint8
                ),
                cv2.IMREAD_COLOR
            )

            gray = cv2.cvtColor(
                image,
                cv2.COLOR_BGR2GRAY
            )

            detector = cv2.CascadeClassifier(
                cv2.data.haarcascades +
                "haarcascade_frontalface_default.xml"
            )

            faces = detector.detectMultiScale(
                gray,
                1.1,
                5
            )

            face_count = len(faces)

            for (x, y, w, h) in faces:

                cv2.rectangle(
                    image,
                    (x, y),
                    (x + w, y + h),
                    (60, 230, 150),
                    2
                )

            st.image(
                cv2.cvtColor(
                    image,
                    cv2.COLOR_BGR2RGB
                ),
                caption="Detected faces in captured image",
                use_container_width=True
            )

        st.metric(
            "Faces detected in captured image",
            face_count
        )

        st.markdown("</div>", unsafe_allow_html=True)


    # ---------- AUDIO CONTEXT ----------
    with right:

        st.markdown(
            "<div class='panel'>",
            unsafe_allow_html=True
        )

        st.subheader("🎙️ Audio Context")

        st.write(
            "Use the microphone to record classroom audio, "
            "or upload a WAV file."
        )

        # MICROPHONE RECORDING
        recorded_audio = mic_recorder(
            start_prompt="🔴 Start recording",
            stop_prompt="⏹️ Stop recording",
            just_once=True,
            use_container_width=True,
            format="wav",
            key="classroom_mic_recorder"
        )

        audio_bytes = None
        audio_source = None

        if recorded_audio and recorded_audio.get("bytes"):

            audio_bytes = recorded_audio["bytes"]

            audio_source = "Microphone recording"


        # AUDIO UPLOAD OPTION
        uploaded_audio = st.file_uploader(
            "Or upload classroom audio (WAV/FLAC)",
            type=["wav", "flac"],
            key="audio_upload"
        )

        if uploaded_audio is not None:

            audio_bytes = uploaded_audio.getvalue()

            audio_source = "Uploaded audio"


        audio_activity = 0
        volume = 0.0


        # AUDIO ANALYSIS
        if audio_bytes:

            st.audio(
                audio_bytes,
                format="audio/wav"
            )

            try:

                volume, audio_activity = analyze_audio(
                    audio_bytes
                )

                st.metric(
                    "Average audio volume",
                    round(volume, 4)
                )

                st.metric(
                    "Sound activity",
                    f"{audio_activity}%"
                )

                st.success(
                    f"{audio_source} analyzed successfully."
                )

            except Exception as error:

                st.error(
                    f"Could not analyze this audio: {error}"
                )

        else:

            st.info(
                "Start recording, press Stop, or upload a WAV file."
            )

        st.markdown("</div>", unsafe_allow_html=True)


        # ---------- AI INSIGHTS ----------
        st.markdown(
            "<div class='panel'>",
            unsafe_allow_html=True
        )

        st.subheader("🤖 AI Insights")

        st.write(
            "Session attendance:",
            f"{attendance_score}%"
        )

        st.write(
            "Audio activity:",
            f"{audio_activity}%"
        )

        st.caption(
            "Insights are based on available session data."
        )

        st.markdown("</div>", unsafe_allow_html=True)


    # ---------- ENGAGEMENT ANALYSIS ----------
    st.divider()

    st.header("📈 Engagement Analysis")

    engagement = round(
        attendance_score * 0.5 +
        audio_activity * 0.5
    )

    a, b = st.columns([1, 2])

    with a:

        st.markdown(
            f"<div class='metric-card'>"
            f"<div class='metric-label'>"
            f"ESTIMATED ENGAGEMENT SCORE"
            f"</div>"
            f"<div class='metric-value'>{engagement}%</div>"
            f"</div>",
            unsafe_allow_html=True
        )

        st.progress(engagement)


    with b:

        st.subheader("💡 Teaching Suggestion")

        if engagement >= 70:

            st.success(
                "Classroom activity is high. "
                "Continue the current approach."
            )

        elif engagement >= 40:

            st.info(
                "Activity is moderate. "
                "Try interactive questions and discussions."
            )

        else:

            st.warning(
                "Activity is low. "
                "Consider examples, videos and group activities."
            )


    # ---------- ATTENDANCE OVERVIEW ----------
    st.divider()

    x, y = st.columns(2)

    with x:

        st.subheader("🏆 Attendance Overview")

        st.metric(
            "Unique students present today",
            present
        )

        st.caption(
            "Attendance is based on manually entered student records."
        )


    with y:

        st.subheader("📋 Recent Attendance")

        st.dataframe(
            load_attendance().tail(5),
            use_container_width=True,
            hide_index=True
        )


    # ---------- LIMITATIONS ----------
    st.caption(
        "Prototype limitation: face detection counts faces in a captured "
        "image; it does not identify students. Audio activity measures "
        "sound intensity, not speech or emotion. Engagement is a demo score."
    )