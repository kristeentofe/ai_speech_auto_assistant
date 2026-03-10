from scipy.io.wavfile import write
import sounddevice as sd
import speech_recognition as sr
import numpy as np
import Database as db
import datetime

class Speech_to_data:
    def __init__(self):

        self.current_data = datetime.datetime.now().strftime("%d-%m-%Y")
        self.samplerate = 1600
        self.duration = 5
        self.recognizer = sr.Recognizer()
    
    def record_speech(self):
        audio_data = sd.rec(int(self.samplerate * self.duration),samplerate=self.samplerate,channels=1)
        sd.wait()
        audio_data = np.int16(self.samplerate * 32767)
        write("record.wav",self.samplerate,audio_data)
        print("successfully voice recorded")

    def convert_speech_to_text(self):
        with sr.AudioFile("recorded.wav") as source:
            audio = self.recognizer.record(source)
        try:
            text = self.recognizer.recognize_google(audio)
            print("testing",text)
        except sr.UnknownValueError:
            print("Hindi maintindihihan")
        except sr.RequestError:
            print("may problema sa internet")


