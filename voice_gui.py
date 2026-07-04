import tkinter as tk
import speech_recognition as sr

def speak_and_analyze():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        status_label.config(text="Listening...")
        window.update()

        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)

        entry.delete(0, tk.END)
        entry.insert(0, text)

        keywords = ["python", "programming", "language", "software"]

        score = 0

        for word in keywords:
            if word.lower() in text.lower():
                score += 2

        score = min(score, 10)

        result_label.config(text=f"Score: {score}/10")
        status_label.config(text="Analysis Complete")

    except:
        status_label.config(text="Could not understand")

window = tk.Tk()
window.title("Voice Concept Analyzer")
window.geometry("500x300")

tk.Label(window, text="Concept Understanding Analyzer").pack(pady=10)

entry = tk.Entry(window, width=60)
entry.pack(pady=10)

tk.Button(window, text="Speak & Analyze", command=speak_and_analyze).pack()

result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

status_label = tk.Label(window, text="")
status_label.pack()

window.mainloop()