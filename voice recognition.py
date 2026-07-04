import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
recognizer = sr.Recognizer()

print("Speak something...")

with sr.Microphone() as source:
    audio = recognizer.listen(source)

try:
    text = recognizer.recognize_google(audio)
    print("You said:", text)

    engine.say("You said " + text)
    engine.runAndWait()

except Exception as e:
    print("Error:", e)