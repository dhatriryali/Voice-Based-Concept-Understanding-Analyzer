import speech_recognition as sr
import pyttsx3

# initialize voice engine
engine = pyttsx3.init()

# initialize recognizer
recognizer = sr.Recognizer()

print("Speak something...")

with sr.Microphone() as source:
    audio = recognizer.listen(source)

try:
    text = recognizer.recognize_google(audio)
    print("You said:", text)

    with open("speech.txt", "a") as file:
        file.write(text + "\n")

    engine.say("You said " + text)
    engine.runAndWait()

except:
    print("Sorry, I could not understand")