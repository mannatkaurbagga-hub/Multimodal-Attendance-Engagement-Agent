
import streamlit as st
import pandas as pd
import numpy as np
import soundfile as sf
import os

st.set_page_config(
    page_title="Multimodal Attendance Agent",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Multimodal Attendance & Engagement Agent")
st.write("Classroom Attendance, Audio Activity and Analytics Dashboard")

st.divider()

# Attendance analysis
st.header("📸 Attendance Analytics")

if os.path.exists("attendance.csv"):
    data = pd.read_csv("attendance.csv")

    st.metric("Total Attendance Records", len(data))
    st.dataframe(data, use_container_width=True)
else:
    st.warning("No attendance records found. Run attendance.py first.")

st.divider()

# Audio analysis
st.header("🎙️ Audio Activity")

audio_score = 0

if os.path.exists("classroom_audio.wav"):
    audio, sample_rate = sf.read("classroom_audio.wav")

    if audio.size > 0:
        volume = float(np.sqrt(np.mean(audio ** 2)))

        if volume > 0.02:
            audio_score = 100

        st.metric("Audio Activity Score", str(audio_score) + "%")
        st.metric("Average Audio Volume", round(volume, 4))
        st.success("Audio recording loaded successfully.")
    else:
        st.warning("Audio recording is empty.")
else:
    st.warning("No audio recording found. Run audio_analysis.py first.")

st.divider()

# Engagement scoring
st.header("📊 Engagement Analysis")

presence_score = 0

if os.path.exists("attendance.csv"):
    data = pd.read_csv("attendance.csv")

    if not data.empty:
        presence_score = 100

engagement_score = int(
    (presence_score * 0.5) + (audio_score * 0.5)
)

st.metric("Estimated Engagement Score", str(engagement_score) + "%")

st.progress(engagement_score)

if engagement_score >= 70:
    st.success("Classroom Activity: High")
    st.write("Suggestion: Continue the current teaching method.")
elif engagement_score >= 40:
    st.info("Classroom Activity: Moderate")
    st.write("Suggestion: Include interactive activities and discussions.")
else:
    st.warning("Classroom Activity: Low")
    st.write("Suggestion: Use examples, videos and interactive teaching.")

st.caption(
    "Note: This is a basic demonstration score based on saved attendance "
    "and audio data. It does not measure individual student attention."
)
