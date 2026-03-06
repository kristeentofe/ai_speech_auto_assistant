import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import speech_recognition as sr

samplerate = 16000
duration = 5

print("Speak now...")

# Record (float32 by default)
audio_data = sd.rec(int(samplerate * duration), samplerate=samplerate, channels=1)
sd.wait()

# Convert float32 to int16 (PCM)
audio_data = np.int16(audio_data * 32767)

# Save as proper PCM WAV
write("recorded.wav", samplerate, audio_data)

# Speech Recognition
recognizer = sr.Recognizer()

with sr.AudioFile("recorded.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio)
    print("You said:", text)
except sr.UnknownValueError:
    print("Hindi maintindihan ang audio.")
except sr.RequestError:
    print("May problem sa internet.")