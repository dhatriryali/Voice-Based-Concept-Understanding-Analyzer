import tkinter as tk

def analyze():
    text = entry.get()

    keywords = ["python", "programming", "language", "software"]

    score = 0

    for word in keywords:
        if word.lower() in text.lower():
            score += 2

    score = min(score, 10)

    result_label.config(text=f"Score: {score}/10")

window = tk.Tk()
window.title("Concept Understanding Analyzer")
window.geometry("400x200")

tk.Label(window, text="Enter your explanation:").pack()

entry = tk.Entry(window, width=50)
entry.pack()

tk.Button(window, text="Analyze", command=analyze).pack()

result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()