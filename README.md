# 🎓 Multimodal Attendance & Engagement Agent

A Python-based classroom monitoring prototype that combines face presence detection and audio activity analysis to generate attendance records, estimate classroom activity, and provide teaching suggestions.

## 📌 Project Overview

The Multimodal Attendance & Engagement Agent demonstrates how computer vision and audio signal analysis can be used together to support classroom monitoring.

The system uses webcam-based face detection and microphone-based audio recording. It combines information from these sources and displays basic analytics through an interactive Streamlit dashboard.

## ✨ Features

- **Face Detection:** Detects faces using OpenCV.
- **Attendance Tracking:** Records presence after a face is detected for a specified duration.
- **Audio Analysis:** Records classroom audio and calculates sound-level features.
- **Multimodal Fusion:** Combines saved attendance and audio information.
- **Engagement Scoring:** Calculates a basic demonstration activity score.
- **Teaching Recommendations:** Suggests teaching approaches based on the activity score.
- **Student Analytics:** Displays attendance records and attendance statistics.
- **Streamlit Dashboard:** Provides a visual interface for the results.

## 🛠️ Technologies Used

- Python
- OpenCV
- NumPy
- Pandas
- SoundDevice
- SoundFile
- Streamlit
- Git and GitHub

## 📂 Project Structure

```text
Multimodal-Attendance-Engagement-Agent/
│
├── attendance.py
├── face_detection.py
├── audio_analysis.py
├── multimodal_fusion.py
├── engagement_scoring.py
├── teaching_suggestions.py
├── student_analytics.py
├── dashboard.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mannatkaurbagga-hub/Multimodal-Attendance-Engagement-Agent.git
```

### 2. Open the project folder

```bash
cd Multimodal-Attendance-Engagement-Agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment on Windows

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## ▶️ How to Run

Run the following modules from the project directory.

**Face Detection**
```bash
python face_detection.py
```

**Attendance Tracking**
```bash
python attendance.py
```

**Audio Analysis**
```bash
python audio_analysis.py
```

**Multimodal Fusion**
```bash
python multimodal_fusion.py
```

**Engagement Scoring**
```bash
python engagement_scoring.py
```

**Teaching Recommendations**
```bash
python teaching_suggestions.py
```

**Student Analytics**
```bash
python student_analytics.py
```

**Launch the Dashboard**
```bash
python -m streamlit run dashboard.py
```

Open the local URL displayed in the terminal to view the dashboard.

## 🔄 System Workflow

1. Capture classroom video through a webcam.
2. Detect face presence and record attendance.
3. Record classroom audio through a microphone.
4. Analyse basic audio features.
5. Combine saved attendance and audio information.
6. Calculate a demonstration activity score.
7. Generate teaching suggestions.
8. Display results through the Streamlit dashboard.

## ⚠️ Current Limitations

- Face detection identifies face presence; it does not recognise individual student identities.
- Attendance is recorded under a generic student label in the current prototype.
- Audio analysis measures sound activity and does not perform speech recognition.
- The engagement score is a simple demonstration estimate, not a scientifically validated measurement of student attention.
- Multimodal fusion uses saved attendance and audio files rather than continuous real-time processing.

## 🔒 Privacy Note

The project uses webcam and microphone access. Users should obtain appropriate consent before recording classroom video or audio.

Generated attendance and audio files are excluded from the public Git repository using `.gitignore`.

## 🎯 Future Scope

- Individual student identification with appropriate consent.
- Real-time audio and video processing.
- Improved speech activity detection.
- More advanced engagement analysis.
- Detailed classroom performance reports.
- Improved analytics and visualisations.

## 👩‍💻 Author

*Mannat Kaur Bagga*

GitHub: [mannatkaurbagga-hub](https://github.com/mannatkaurbagga-hub)

---

⭐ If you find this project interesting, feel free to explore the repository!