import tkinter as tk
from tkinter import messagebox
import json
import os

NOTES_FILE = "notes.json"

#  Load notes from file 
def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r") as f:
            return json.load(f)
    return {}

# Save notes to file
def save_notes():
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=4)

notes = load_notes()
current_title = None

# Main window 
root = tk.Tk()
root.title("Notes App")
root.geometry("520x440")
root.configure(bg="#ffeef2")

# Home Page
home_frame = tk.Frame(root, bg="#ffeef2")
home_frame.pack(fill="both", expand=True)

header = tk.Label(home_frame, text="📒 My Notes", font=("Segoe UI", 16, "bold"), bg="#ffeef2", fg="#d6336c")
header.pack(pady=10)

notes_list = tk.Listbox(
    home_frame, height=12, width=50, font=("Segoe UI", 11),
    bg="#fff", fg="#333",
    selectbackground="#d6336c", selectforeground="white",
    relief="solid", borderwidth=2, highlightthickness=2,
    highlightbackground="#d6336c", highlightcolor="#007bff"
)
notes_list.pack(pady=10, padx=10)

def update_notes_list():
    notes_list.delete(0, tk.END)
    for title in notes:
        notes_list.insert(tk.END, title)

# Editor Page
editor_frame = tk.Frame(root, bg="#fff")

tk.Label(editor_frame, text="Title:", font=("Segoe UI", 10)).pack(pady=(10, 0))
title_entry = tk.Entry(
    editor_frame, width=40, font=("Segoe UI", 11),
    bd=2, relief="solid", highlightthickness=2,
    highlightbackground="#d6336c", highlightcolor="#007bff"
)
title_entry.pack(pady=5)

tk.Label(editor_frame, text="Content:", font=("Segoe UI", 10)).pack(pady=(10, 0))
content_entry = tk.Text(
    editor_frame, height=10, width=50, font=("Segoe UI", 11),
    bd=2, relief="solid", highlightthickness=2,
    highlightbackground="#d6336c", highlightcolor="#007bff"
)
content_entry.pack(pady=5, padx=10)

def show_home():
    editor_frame.pack_forget()
    home_frame.pack(fill="both", expand=True)
    update_notes_list()

def show_editor(title=None):
    home_frame.pack_forget()
    editor_frame.pack(fill="both", expand=True)
    if title and title in notes:
        title_entry.delete(0, tk.END)
        title_entry.insert(0, title)
        content_entry.delete("1.0", tk.END)
        content_entry.insert(tk.END, notes[title])
    else:
        title_entry.delete(0, tk.END)
        content_entry.delete("1.0", tk.END)

# Save Note
def save_note():
    global current_title
    new_title = title_entry.get().strip()
    content = content_entry.get("1.0", tk.END).strip()
    if not new_title or not content:
        messagebox.showwarning("Missing Info", "Please fill in both fields.")
        return
    notes[new_title] = content
    current_title = new_title
    save_notes()
    messagebox.showinfo("Saved", f"Note '{new_title}' saved successfully!")
    show_home()

# Delete Note
def delete_note():
    selection = notes_list.curselection()
    if selection:
        title = notes_list.get(selection[0])
        confirm = messagebox.askyesno("Delete", f"Delete note '{title}'?")
        if confirm:
            del notes[title]
            save_notes()
            update_notes_list()
    else:
        messagebox.showinfo("No Selection", "Please select a note to delete.")

# Buttons on Editor
tk.Button(editor_frame, text="Save", command=save_note, bg="#28a745", fg="white", width=12).pack(pady=(5, 10))
tk.Button(editor_frame, text="Back to Home", command=show_home, bg="#6c757d", fg="white", width=12).pack(pady=5)

# Buttons on Home
btn_frame = tk.Frame(home_frame, bg="#ffeef2")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", command=lambda: show_editor(), bg="#007bff", fg="white", width=12).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Delete", command=delete_note, bg="#dc3545", fg="white", width=12).grid(row=0, column=1, padx=5)

# Double-click to open editor
def open_selected(event):
    selection = notes_list.curselection()
    if selection:
        title = notes_list.get(selection[0])
        show_editor(title)

notes_list.bind("<Double-Button-1>", open_selected)

# Start at Home
show_home()

root.mainloop()