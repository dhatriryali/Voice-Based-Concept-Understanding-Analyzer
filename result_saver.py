import speech_recognition as sr

keywords = ["python", "programming", "language", "software"]

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Explain about Python...")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio)

    score = 0

    for word in keywords:
        if word.lower() in text.lower():
            score += 2

    score = min(score, 10)

    print("\nYou said:")
    print(text)

    print("\nUnderstanding Score:", score, "/10")

    with open("results.txt", "a") as file:
        file.write(f"Answer: {text}\n")
        file.write(f"Score: {score}/10\n")
        file.write("-" * 30 + "\n")

    print("\nResult saved to results.txt")

except:
    print("Could not understand.")