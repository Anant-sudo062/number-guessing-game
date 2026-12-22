import tkinter as tk
import random
from tkinter import messagebox 

#random number generation
random_number = random.randint(1, 100)
attempts = 0
max_attempts = 7

#game functioning
def check_guess():
    global attempts
    guess = guess_entry.get()
    
    #check for empty/invalid input
    if not guess.isdigit():
        feedback_label.config(
            text="Please enter a valid number!",
            fg="#F8F6F0"
        )
        return
    
    guess = int(guess)
    
    #check number range
    if guess < 1 or guess > 100:
        feedback_label.config(
            text="Enter a number between 1 and 100!",
            fg="#CF6161"
        )
        return
    
    #attempt counts
    attempts += 1
    remaining = max_attempts - attempts
    
    attempts_label.config(
        text=f"Attempts Remaining: {remaining}"
    )
    if guess < random_number:
        if remaining == 0:
            feedback_label.config(
                text=f"Game Over! The number was {random_number}.",
                fg="#CF6161"
            )
            guess_button.config(state="disabled")
        else:
            feedback_label.config(
                text="Too Low! Try a higher number.",
                fg="#F8F6F0"
            )
    elif guess > random_number:
        if remaining == 0:
            feedback_label.config(
                text=f"Game Over! The number was {random_number}.",
                fg="#CF6161"
            )
            guess_button.config(state="disabled")
        else:
            feedback_label.config(
                text="Too High! Try a lower number.",
                fg="#F8F6F0"
            )
    else:
        feedback_label.config(
            text=f"Congratulations! You guessed the number {random_number} in {attempts} attempts.",
            fg="#A0F2A0"
        )
        guess_button.config(state="disabled")

#restart game function
def restart_game():
    global random_number, attempts
    random_number = random.randint(1, 100)
    attempts = 0
    
    attempts_label.config(
        text=f"Attempts Remaining: {max_attempts}"
    )
    feedback_label.config(
        text="New game started! Make your guess.",
        fg="#F8F6F0"
    )
    guess_entry.delete(0, tk.END)
    guess_button.config(state="normal")

#application window
root = tk.Tk()
root.title("Number guessing game")
root.geometry("500x500")
root.resizable(False, False)
root.configure(bg="#292929")

#heading
title_label = tk.Label(
    root,
    text="GUESS THE NUMBER",
    font=("Arial", 24, "bold"),
    fg="#F2E6D0",
    bg="#292929"
)
title_label.pack(pady=(60, 10))

#subtitle
subtitle_label = tk.Label(
    root,
    text="I'm thinking of a number between 1 and 100.",
    font=("Arial", 11),
    fg="#BDB6AA",
    bg="#292929"
)
subtitle_label.pack(pady=10)

#input field
guess_entry = tk.Entry(
    root,
    font=("Arial", 18),
    width=12,
    justify="center",
    bg="#3A3A3A",
    fg="#F2E6D0",
    insertbackground="#F2E6D0",
    relief="flat",
    highlightthickness=1,
    highlightbackground="#555555",
    highlightcolor="#E9A66A"
)
guess_entry.pack(pady=30, ipady=10)

#feedback label
feedback_label = tk.Label(
    root,
    text="Enter your guess above!",
    font=("Arial", 11),
    fg="#F2E6D0",
    bg="#292929"
)
feedback_label.pack(pady=15)

#attempt counter
attempts_label = tk.Label(
    root,
    text=f"Attempts Remaining: {max_attempts}",
    font=("Arial", 11, "bold"),
    fg="#BDB6AA",
    bg="#292929"
)
attempts_label.pack(pady=10)

#guess button
guess_button = tk.Button(
    root,
    text="GUESS",
    font=("Arial", 12, "bold"),
    bg="#E9A66A",
    fg="#F2E6D0",
    activebackground="#D98F50",
    activeforeground="#F2E6D0",
    relief="flat",
    borderwidth=0,
    cursor="hand2",
    width=15,
    pady=10,
    command=check_guess
)
guess_button.pack(pady=10)

#restart button
restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 11, "bold"),
    bg="#3A3A3A",
    fg="#F2E6D0",
    activebackground="#555555",
    activeforeground="#F2E6D0",
    relief="flat",
    borderwidth=0,
    cursor="hand2",
    width=15,
    pady=8,
    command=restart_game
)
restart_button.pack(pady=15)

root.mainloop()