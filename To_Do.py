
import tkinter as tk
from tkinter import messagebox, simpledialog

# Task storage
tasks = []

# Update the list display
def update_listbox():
    task_listbox.delete(0, tk.END)
    for idx, task in enumerate(tasks):
        status = "✔️" if task["done"] else "❌"
        task_listbox.insert(tk.END, f"{idx+1}. {status} {task['title']}")

# Add a new task
def add_task():
    task_title = task_entry.get().strip()
    if not task_title:
        messagebox.showwarning("Input Error", "Please enter a task.")
        return
    tasks.append({"title": task_title, "done": False})
    task_entry.delete(0, tk.END)
    update_listbox()

# Get task number from input
def get_task_index():
    try:
        num = int(task_number_entry.get().strip()) - 1
        if num < 0 or num >= len(tasks):
            raise IndexError
        return num
    except:
        messagebox.showerror("Error", "Please enter a valid task number.")
        return None

# Edit task by number
def edit_task():
    index = get_task_index()
    if index is not None:
        old_title = tasks[index]["title"]
        new_title = simpledialog.askstring("Edit Task", "Update task:", initialvalue=old_title)
        if new_title:
            tasks[index]["title"] = new_title.strip()
            update_listbox()

# Delete task by number
def delete_task():
    index = get_task_index()
    if index is not None:
        del tasks[index]
        update_listbox()
        task_number_entry.delete(0, tk.END)

# Toggle done/undone by number
def toggle_done():
    index = get_task_index()
    if index is not None:
        tasks[index]["done"] = not tasks[index]["done"]
        update_listbox()

# GUI setup
root = tk.Tk()
root.title("Numbered To-Do List")
root.geometry("450x550")
root.resizable(False, False)

# Add task entry
tk.Label(root, text="New Task:").pack(pady=5)
task_entry = tk.Entry(root, width=40, font=("Arial", 12))
task_entry.pack(pady=5)
tk.Button(root, text="Add Task", bg="#4caf50", fg="white", command=add_task).pack()

# Task list display
tk.Label(root, text="Your Tasks:").pack(pady=5)
task_listbox = tk.Listbox(root, width=50, height=12, font=("Arial", 12))
task_listbox.pack(pady=5)

# Input for task number
tk.Label(root, text="Enter Task Number:").pack(pady=5)
task_number_entry = tk.Entry(root, width=10, font=("Arial", 12), justify="center")
task_number_entry.pack(pady=5)

# Buttons for edit, toggle, delete
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Edit Task", bg="#2196f3", fg="white", width=15, command=edit_task).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Mark Done/Undone", bg="#9c27b0", fg="white", width=15, command=toggle_done).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Delete Task", bg="#f44336", fg="white", width=15, command=delete_task).grid(row=2, column=0, padx=5, pady=5)

# Start app
root.mainloop()
