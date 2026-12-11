# Multimodal Attendance & Engagement Agent

## Project Workflow

### 1. Start the Application
The teacher opens the Multimodal Attendance & Engagement Agent dashboard.

### 2. Attendance Management
The teacher manually enters student attendance details through the dashboard.

### 3. Camera Input
The system allows the teacher to capture a classroom image using a webcam. OpenCV is used for basic face detection.

### 4. Audio Input
The teacher records classroom audio using the microphone or uploads an existing audio file.

### 5. Audio Analysis
The system processes the audio and calculates basic audio features such as volume (RMS) and zero-crossing rate.

### 6. Data Processing
The attendance information and audio analysis results are processed by the system.

### 7. Engagement Score
A demo engagement score is calculated using attendance and audio activity as input indicators.

### 8. Teaching Suggestions
Based on the demo score, the dashboard displays suggestions that may help the teacher improve classroom participation.

### 9. Analytics Dashboard
The teacher can view attendance records, engagement indicators, audio insights, and session information.

### 10. Final Output
The dashboard presents the processed information in a visual and easy-to-understand format.

## Workflow Diagram

Start Application  
↓  
Attendance + Camera + Audio Input  
↓  
Face Detection + Audio Analysis  
↓  
Data Processing  
↓  
Demo Engagement Score  
↓  
Teaching Suggestions + Analytics  
↓  
Final Dashboard Output

## Current Prototype Limitations
- Face detection does not identify individual students.
- Audio analysis does not transcribe speech.
- The system does not recognize emotions.
- The engagement score is an illustrative demo indicator, not a direct measurement of attention.