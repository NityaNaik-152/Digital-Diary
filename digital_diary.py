from tkinter import *
from tkinter import messagebox
from tkinter import simpledialog
from tkinter.scrolledtext import ScrolledText
import os
from datetime import datetime

# ---------------- MAIN WINDOW ----------------

root = Tk()
root.title("Digital Diary")
root.geometry("600x500")
root.config(bg="lightblue")

DIARY_FOLDER = "Diary_Entries"

# Create folder if not exists
if not os.path.exists(DIARY_FOLDER):
    os.makedirs(DIARY_FOLDER)

# ---------------- PASSWORD PROTECTION ----------------

password = simpledialog.askstring("Password", "Enter Diary Password:", show='*')

if password != "1234":
    messagebox.showerror("Error", "Wrong Password!")
    root.destroy()

# ---------------- FUNCTIONS ----------------

def save_note():
    note = text_area.get(1.0, END)

    if note.strip() == "":
        messagebox.showwarning("Warning", "Diary note is empty!")
        return

    date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{DIARY_FOLDER}/{date}.txt"

    with open(filename, "w") as file:
        file.write(note)

    messagebox.showinfo("Saved", "Diary entry saved successfully!")
    text_area.delete(1.0, END)


def search_note():
    keyword = search_entry.get()

    if keyword == "":
        messagebox.showwarning("Warning", "Enter keyword to search!")
        return

    found = False

    for file in os.listdir(DIARY_FOLDER):
        filepath = os.path.join(DIARY_FOLDER, file)

        with open(filepath, "r") as f:
            content = f.read()

            if keyword.lower() in content.lower():
                found = True

                result_window = Toplevel(root)
                result_window.title(file)
                result_window.geometry("500x400")

                result_text = ScrolledText(result_window)
                result_text.pack(fill=BOTH, expand=True)

                result_text.insert(END, content)

    if not found:
        messagebox.showinfo("Search", "No matching notes found!")


def clear_note():
    text_area.delete(1.0, END)

# ---------------- HEADING ----------------

title = Label(
    root,
    text="Digital Diary with Password Lock",
    font=("Arial", 18, "bold"),
    bg="lightblue",
    fg="darkblue"
)
title.pack(pady=10)

# ---------------- TEXT AREA ----------------

text_area = ScrolledText(root, width=60, height=18, font=("Arial", 12))
text_area.pack(pady=10)

# ---------------- BUTTONS ----------------

button_frame = Frame(root, bg="lightblue")
button_frame.pack(pady=10)

save_btn = Button(
    button_frame,
    text="Save Note",
    font=("Arial", 12),
    bg="green",
    fg="white",
    command=save_note
)
save_btn.grid(row=0, column=0, padx=10)

clear_btn = Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=clear_note
)
clear_btn.grid(row=0, column=1, padx=10)

# ---------------- SEARCH SECTION ----------------

search_frame = Frame(root, bg="lightblue")
search_frame.pack(pady=10)

search_label = Label(
    search_frame,
    text="Search Note:",
    font=("Arial", 12),
    bg="lightblue"
)
search_label.grid(row=0, column=0, padx=5)

search_entry = Entry(search_frame, width=25, font=("Arial", 12))
search_entry.grid(row=0, column=1, padx=5)

search_btn = Button(
    search_frame,
    text="Search",
    font=("Arial", 12),
    bg="blue",
    fg="white",
    command=search_note
)
search_btn.grid(row=0, column=2, padx=5)

# ---------------- RUN WINDOW ----------------

root.mainloop()