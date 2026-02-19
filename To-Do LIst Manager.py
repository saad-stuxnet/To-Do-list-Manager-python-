import tkinter as tk                     # Tkinter library import ki GUI banane ke liye
from tkinter import messagebox          # Popup messages ke liye messagebox import kiya

tasks = []                               # Ye empty list hai jisme tasks store honge

# ---------------- LIST UPDATE FUNCTION ----------------
def update_listbox():                    # Function jo listbox ko refresh karega
    listbox.delete(0, tk.END)            # Purani listbox items clear kar diye
    for task in tasks:                   # Har task ko ek-ek karke list se uthaya
        status = "✔️" if task["done"] else "❌"   # Agar task done hai to tick, warna cross
        listbox.insert(tk.END, f"{task['title']} [{status}]")  
        # Listbox me task ka title aur status insert kiya

# ---------------- ADD TASK FUNCTION ----------------
def add_task():                          # Ye function Add button pe chalega
    title = entry.get()                  # Entry box se user ka likha hua text liya
    
    if title == "":                      # Agar entry khaali hai
        messagebox.showwarning("Warning", "Task cannot be empty")  
        # Warning popup dikhaya
        return                           # Function yahi stop ho jayega

    tasks.append({"title": title, "done": False})  
    # Naya task dictionary ke form me list me add kiya

    entry.delete(0, tk.END)              # Entry box clear kar diya
    update_listbox()                     # Listbox refresh kar diya

# ---------------- MARK DONE FUNCTION ----------------
def mark_done():                         # Ye function Mark Done button pe chalega
    try:
        index = listbox.curselection()[0]   # Jo task select hai uska index liya
        tasks[index]["done"] = True         # Us task ko done = True kar diya
        update_listbox()                   # List refresh kar di
    except:
        messagebox.showwarning("Warning", "Select a task first")  
        # Agar koi task select nahi tha to warning popup

# ---------------- DELETE TASK FUNCTION ----------------
def delete_task():                       # Ye function Delete button pe chalega
    try:
        index = listbox.curselection()[0]   # Selected task ka index liya
        tasks.pop(index)                    # List se us task ko remove kar diya
        update_listbox()                   # List refresh kar di
    except:
        messagebox.showwarning("Warning", "Select task first")  
        # Agar select nahi kiya to warning

# ---------------- GUI WINDOW ----------------
root = tk.Tk()                           # Main window banayi
root.title("To-Do List App")             # Window ka title set kiya
root.geometry("350x400")                 # Window size set ki (width x height)

# ---------------- ENTRY BOX ----------------
entry = tk.Entry(root, width=30)         # Text input box banaya
entry.pack(pady=10)                      # Window me show kiya + upar niche space di

# ---------------- BUTTONS ----------------
add_btn = tk.Button(root, text="Add Task", command=add_task)  
# Add button banaya aur click pe add_task function chalega
add_btn.pack(pady=5)

done_btn = tk.Button(root, text="Mark Done", command=mark_done)  
# Mark Done button banaya
done_btn.pack(pady=5)

del_btn = tk.Button(root, text="Delete Task", command=delete_task)  
# Delete button banaya
del_btn.pack(pady=5)

# ---------------- LISTBOX ----------------
listbox = tk.Listbox(root, width=40, height=10)  
# Listbox banaya jisme tasks dikhenge
listbox.pack(pady=10)

# ---------------- MAIN LOOP ----------------
root.mainloop()                          # Program ko run rakhne ke liye main loop
