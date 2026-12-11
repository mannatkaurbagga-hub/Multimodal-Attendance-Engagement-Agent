
import csv
import os
import soundfile as sf
import numpy as np

# Check attendance data
face_detected = False

if os.path.exists("attendance.csv"):
    with open("attendance.csv", "r") as file:
        records = list(csv.reader(file))

    if len(records) > 1:
        face_detected = True

# Check audio data
audio_active = False

if os.path.exists("classroom_audio.wav"):
    audio, sample_rate = sf.read("classroom_audio.wav")

    volume = np.sqrt(np.mean(audio ** 2))

    if volume > 0.02:
        audio_active = True

# Combine vision and audio signals
print("\n--- MULTIMODAL ANALYSIS ---")

print("Face Attendance:", face_detected)
print("Audio Activity:", audio_active)

if face_detected and audio_active:
    print("Classroom Status: Face recorded and sound active")

elif face_detected:
    print("Classroom Status: Face recorded, low audio activity")

elif audio_active:
    print("Classroom Status: Sound active, no attendance record")

else:
    print("Classroom Status: Low activity detected")

print("Multimodal Fusion Completed!")
