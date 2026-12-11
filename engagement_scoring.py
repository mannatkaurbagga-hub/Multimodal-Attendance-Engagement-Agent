
import os
import csv
import soundfile as sf
import numpy as np

# Check attendance record
presence_score = 0

if os.path.exists("attendance.csv"):
    with open("attendance.csv", "r") as file:
        records = list(csv.reader(file))

    if len(records) > 1:
        presence_score = 100

# Check audio activity
audio_score = 0

if os.path.exists("classroom_audio.wav"):
    audio, sample_rate = sf.read("classroom_audio.wav")

    if audio.size > 0:
        volume = np.sqrt(np.mean(audio ** 2))

        if volume > 0.02:
            audio_score = 100

# Calculate demo engagement score
engagement_score = int(
    (presence_score * 0.5) + (audio_score * 0.5)
)

print("\n--- ENGAGEMENT SCORING ---")
print("Presence Score:", presence_score)
print("Audio Activity Score:", audio_score)
print("Estimated Engagement Score:", engagement_score, "%")

if engagement_score >= 70:
    print("Classroom Activity: High")
elif engagement_score >= 40:
    print("Classroom Activity: Moderate")
else:
    print("Classroom Activity: Low")

print("Engagement Scoring Completed!")
