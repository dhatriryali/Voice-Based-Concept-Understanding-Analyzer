import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak now...")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio)

    print("\nYou said:")
    print(text)

    words = len(text.split())

    score = min(words, 10)

    print("\nNumber of words:", words)
    print("Understanding Score:", score, "/10")

except:
    print("Sorry, could not understand.")