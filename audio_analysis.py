
import sounddevice as sd
import soundfile as sf
import numpy as np

duration = 10
sample_rate = 22050

print("Recording started...")
print("Speak something for 10 seconds!")

# Record audio
audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1
)

sd.wait()

# Save recording
sf.write("classroom_audio.wav", audio, sample_rate)

print("Recording saved successfully!")

# Analyse audio using NumPy
audio_data = audio.flatten()

# Calculate average volume
average_volume = np.sqrt(np.mean(audio_data ** 2))

# Calculate zero crossing rate
zero_crossings = np.mean(
    np.signbit(audio_data[1:]) != np.signbit(audio_data[:-1])
)

print("\n--- AUDIO ANALYSIS ---")
print("Average Volume:", round(float(average_volume), 4))
print("Audio Activity:", round(float(zero_crossings), 4))

if average_volume > 0.02:
    print("Audio Status: Active sound detected")
else:
    print("Audio Status: Low sound detected")

print("Analysis completed!")
# Speech and silence activity analysis

if average_volume < 0.005:
    print("Environment: Mostly silent")
elif average_volume < 0.02:
    print("Environment: Low-level sound or background noise")
else:
    print("Environment: Loud sound or possible speech")

print("Speech activity analysis completed!")