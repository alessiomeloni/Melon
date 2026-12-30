import speech_recognition as sr
from gtts import gTTS
import os
r = sr.Recognizer()
with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source)
    
    while True:
        audio = r.listen(source)
        try:
            print("I'm Here")
            voice = r.recognize_google(audio)
            tts = gTTS(voice,lang="en")
            tts.save("melon.mp3")
            os.system("mpg123 melon.mp3")

        except sr.UnknownValueError:
            print("I don' understand")
