import random
import tkinter as tk

# here are the grouped answers and the source (I just used the actual sayings from the ball) https://magic-8ball.com/magic-8-ball-answers/ 

positive = [
    "It is certain!",
    "Without a doubt!",
    "You may rely on it!",
    "Yes, definitely!!!"
]

neutral = [
    "Reply hazy, try again...",
    "Ask again later.",
    "Better not tell you now..."
]

negative = [
    "Don’t count on it.",
    "My reply is no.",
    "Very doubtful."
]

all_answers = positive + neutral + negative

def ask_question():
    question = entry.get()
    
    if question.strip() == "":
        result_label.config(text="Please ask a question first!")
        return

    answer = random.choice(all_answers)

    if answer in positive:
        extra = "That’s a positive sign! ✅"
    elif answer in neutral:
        extra = "Ummmmmmm... seems uncertain. 🤔"
    else:
        extra = "Oof, that doesn’t sound too good. ❌"

    result_label.config(text=f"🎱 says: {answer}\n{extra}")

def clear():
    entry.delete(0, tk.END)
    result_label.config(text="")

root = tk.Tk()
root.title("Magic 8 Ball 🎱")
root.geometry("400x300")

title_label = tk.Label(root, text="Ask the Magic 8 Ball", font=("Arial", 16))
title_label.pack(pady=10)

entry = tk.Entry(root, width=40)
entry.pack(pady=10)

ask_button = tk.Button(root, text="Ask 🎱", command=ask_question)
ask_button.pack(pady=5)


clear_button = tk.Button(root, text="Clear", command=clear)
clear_button.pack(pady=5)


result_label = tk.Label(root, text="", wraplength=300, justify="center")
result_label.pack(pady=20)


root.mainloop()
