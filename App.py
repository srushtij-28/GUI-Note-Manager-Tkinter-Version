import tkinter as tk

FILE = "notes.txt"

def load_notes():
    try:
        with open(FILE, "r") as file:
            return file.readlines()
    except:
        return []

def save_notes(notes):
    with open(FILE, "w") as file:
        file.writelines(notes)

def add_note():
    note = entry.get()
    if note:
        notes = load_notes()
        notes.append(note + "\n")
        save_notes(notes)
        entry.delete(0, tk.END)
        refresh_notes()

def delete_note():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        notes = load_notes()
        notes.pop(index)
        save_notes(notes)
        refresh_notes()

def refresh_notes():
    listbox.delete(0, tk.END)
    for note in load_notes():
        listbox.insert(tk.END, note.strip())

# GUI setup
root = tk.Tk()
root.title("Note Manager")

entry = tk.Entry(root, width=40)
entry.pack(pady=10)

add_btn = tk.Button(root, text="Add Note", command=add_note)
add_btn.pack()

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

delete_btn = tk.Button(root, text="Delete Selected", command=delete_note)
delete_btn.pack()

refresh_notes()

root.mainloop()
