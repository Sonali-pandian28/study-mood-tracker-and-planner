import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime

# File to store data
FILE_NAME = "study_data.json"

# Load existing data
def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

# Save data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Add entry
def add_entry():
    task = task_entry.get()
    mood = mood_var.get()

    if task == "":
        messagebox.showwarning("Input Error", "Please enter a task")
        return

    data = load_data()

    entry = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "task": task,
        "mood": mood
    }

    data.append(entry)
    save_data(data)

    messagebox.showinfo("Success", "Entry Added!")

    task_entry.delete(0, tk.END)

# View entries
def view_entries():
    data = load_data()
    output.delete("1.0", tk.END)

    for entry in data:
        output.insert(tk.END, f"{entry['date']}\n")
        output.insert(tk.END, f"Task: {entry['task']}\n")
        output.insert(tk.END, f"Mood: {entry['mood']}\n")
        output.insert(tk.END, "-"*30 + "\n")

# GUI Setup
root = tk.Tk()
root.title("Study Mood Tracker & Planner")
root.geometry("500x500")

# Task input
tk.Label(root, text="Enter Study Task:").pack()
task_entry = tk.Entry(root, width=40)
task_entry.pack()

# Mood selection
tk.Label(root, text="Select Mood:").pack()

mood_var = tk.StringVar(value="Happy")

tk.Radiobutton(root, text="Happy 😄", variable=mood_var, value="Happy").pack()
tk.Radiobutton(root, text="Neutral 😐", variable=mood_var, value="Neutral").pack()
tk.Radiobutton(root, text="Sad 😔", variable=mood_var, value="Sad").pack()

# Buttons
tk.Button(root, text="Add Entry", command=add_entry).pack(pady=5)
tk.Button(root, text="View Entries", command=view_entries).pack(pady=5)

# Output box
output = tk.Text(root, height=15, width=60)
output.pack()

root.mainloop()