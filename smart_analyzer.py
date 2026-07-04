import speech_recognition as sr

keywords = ["python", "programming", "language", "software"]

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Explain about Python...")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio)

    print("\nYou said:")
    print(text)

    score = 0

    for word in keywords:
        if word.lower() in text.lower():
            score += 2

    score = min(score, 10)

    print("\nUnderstanding Score:", score, "/10")

except:
    print("Could not understand.")