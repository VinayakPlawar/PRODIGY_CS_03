import tkinter as tk
from tkinter import messagebox
import re

def check_strength():
    password = entry.get()

    strength = 0
    feedback = []

    # Length
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("❌ Minimum 8 characters required.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one uppercase letter.")

    # Lowercase
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one lowercase letter.")

    # Number
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one number.")

    # Special Character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one special character.")

    levels = {
        1: "Very Weak",
        2: "Weak",
        3: "Moderate",
        4: "Strong",
        5: "Very Strong"
    }

    # Result message
    msg = f"Password Strength: {levels[strength]}\n\n"
    
    if feedback:
        msg += "Suggestions:\n" + "\n".join(feedback)
    else:
        msg += "✔ Your password is strong!"

    messagebox.showinfo("Password Result", msg)



root = tk.Tk()
root.title("Password Complexity Checker")
root.geometry("500x400")

tk.Label(root, text="Password Complexity Checker", 
         font=("Arial", 20, "bold")).pack(pady=20)

entry = tk.Entry(root, width=40, font=("Arial", 16), show="*")
entry.pack(pady=20)

tk.Button(root, text="Check Strength", font=("Arial", 16), 
          command=check_strength).pack(pady=20)

root.mainloop()
