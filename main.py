# ================= SMART TO-DO PRO =================

import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import Calendar
from PIL import Image
import json
import os

# ================= APP SETTINGS =================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("1000x700")
app.title("Smart To-Do Pro")

# ================= FILES =================

USERS_FILE = "users.json"
TASKS_FILE = "tasks.json"

# ================= LOAD DATA =================

def load_data(file):

    if not os.path.exists(file):
        return []

    try:
        with open(file, "r") as f:
            return json.load(f)

    except:
        return []

# ================= SAVE DATA =================

def save_data(file, data):

    with open(file, "w") as f:
        json.dump(data, f, indent=4)

users = load_data(USERS_FILE)
tasks = load_data(TASKS_FILE)

current_user = None

# ================= REGISTER =================

def register():

    email = email_entry.get()
    password = password_entry.get()

    if email == "" or password == "":

        messagebox.showerror("Error", "Fill all fields")
        return

    for user in users:

        if user["email"] == email:

            messagebox.showerror("Error", "Account already exists")
            return

    users.append({
        "email": email,
        "password": password
    })

    save_data(USERS_FILE, users)

    messagebox.showinfo("Success", "Account Created Successfully ✅")

# ================= LOGIN =================

def login():

    global current_user

    email = email_entry.get()
    password = password_entry.get()

    for user in users:

        if user["email"] == email and user["password"] == password:

            current_user = user

            login_page.place_forget()
            dashboard_frame.pack(fill="both", expand=True)

            # ✅ UPDATED PART
            name = current_user['email'].split("@")[0]
            welcome_label.configure(text=f"Welcome {name.capitalize()} 👋")

            load_tasks()
            update_dashboard()

            return

    messagebox.showerror("Error", "Invalid Email or Password")

# ================= ADD TASK =================

def add_task():

    title = task_entry.get()
    category = category_option.get()
    priority = priority_option.get()
    due_date = cal.get_date()

    if title == "":

        messagebox.showerror("Error", "Enter Task")
        return

    task = {
        "user": current_user["email"],
        "title": title,
        "category": category,
        "priority": priority,
        "due": due_date,
        "completed": False
    }

    tasks.append(task)
    save_data(TASKS_FILE, tasks)

    task_entry.delete(0, "end")

    messagebox.showinfo("Success", "Task Added Successfully ✅")

    load_tasks()
    update_dashboard()

# ================= COMPLETE TASK =================

def complete_task(index):

    tasks[index]["completed"] = True
    save_data(TASKS_FILE, tasks)

    messagebox.showinfo("Completed", "Task Completed ✅")

    load_tasks()
    update_dashboard()

# ================= DELETE TASK =================

def delete_task(index):

    tasks.pop(index)
    save_data(TASKS_FILE, tasks)

    load_tasks()
    update_dashboard()

# ================= LOAD TASKS =================

def load_tasks():

    for widget in task_frame.winfo_children():
        widget.destroy()

    search = search_entry.get().lower()
    found = False

    for index, task in enumerate(tasks):

        if task["user"] != current_user["email"]:
            continue

        if search not in task["title"].lower():
            continue

        found = True

        text = f"📌 {task['title']} | {task['category']} | {task['priority']} | 📅 {task['due']}"

        if task["priority"] == "High":
            text += " 🔥"

        if task["completed"]:
            text += " ✅"

        card = ctk.CTkFrame(task_frame, fg_color="white", corner_radius=10)
        card.pack(fill="x", padx=10, pady=7)

        task_label = ctk.CTkLabel(
            card,
            text=text,
            font=("Arial", 14, "bold"),
            text_color="black"
        )
        task_label.pack(side="left", padx=10, pady=10)

        complete_btn = ctk.CTkButton(
            card,
            text="Complete",
            width=90,
            fg_color="green",
            hover_color="darkgreen",
            command=lambda i=index: complete_task(i)
        )
        complete_btn.pack(side="right", padx=5)

        delete_btn = ctk.CTkButton(
            card,
            text="Delete",
            width=70,
            fg_color="red",
            hover_color="darkred",
            command=lambda i=index: delete_task(i)
        )
        delete_btn.pack(side="right", padx=5)

    if not found:
        ctk.CTkLabel(
            task_frame,
            text="No Tasks Found 📭",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

# ================= DASHBOARD =================

def update_dashboard():

    completed = 0
    pending = 0
    priority_tasks = []

    for task in tasks:

        if task["user"] == current_user["email"]:

            if task["completed"]:
                completed += 1
            else:
                pending += 1

            if task["priority"] == "High":
                priority_tasks.append(task["title"])

    dashboard_label.configure(
        text=f"Completed: {completed} | Pending: {pending}"
    )

    if priority_tasks:
        suggestion_label.configure(
            text=f"🧠 Today Focus On → {priority_tasks[0]}"
        )
    else:
        suggestion_label.configure(
            text="🎉 Great Job!"
        )

# ================= BACKGROUND IMAGE =================

bg_image = ctk.CTkImage(
    light_image=Image.open("todo.png"),
    dark_image=Image.open("todo.png"),
    size=(1000, 700)
)

bg_label = ctk.CTkLabel(app, image=bg_image, text="")
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ================= LOGIN PAGE =================

login_page = ctk.CTkFrame(app, fg_color="transparent")
login_page.place(relx=0.5, rely=0.5, anchor="center")

title = ctk.CTkLabel(
    login_page,
    text="SMART TO-DO PRO",
    font=("Helvetica", 32, "bold"),
    text_color="#0B3B75",
    fg_color="white",
    corner_radius=5,
    padx=15,
    pady=5
)
title.pack(pady=15)

subtitle = ctk.CTkLabel(
    login_page,
    text="Manage Your Daily Tasks Easily",
    font=("Arial", 18),
    text_color="black",
    fg_color="white",
    corner_radius=5,
    padx=10,
    pady=4
)
subtitle.pack(pady=5)

login_box = ctk.CTkFrame(login_page, width=420, height=250, fg_color="white", corner_radius=10)
login_box.pack(pady=20)

email_label = ctk.CTkLabel(login_box, text="Email", font=("Arial", 18, "bold"))
email_label.place(x=40, y=50)

email_entry = ctk.CTkEntry(login_box, width=220, height=35, font=("Arial", 14))
email_entry.place(x=150, y=50)

password_label = ctk.CTkLabel(login_box, text="Password", font=("Arial", 18, "bold"))
password_label.place(x=40, y=120)

password_entry = ctk.CTkEntry(login_box, width=220, height=35, show="*", font=("Arial", 14))
password_entry.place(x=150, y=120)

login_btn = ctk.CTkButton(login_box, text="Login", width=200, height=40, command=login)
login_btn.place(relx=0.5, y=210, anchor="center")

account_label = ctk.CTkLabel(
    login_page,
    text="Don't Have An Account?",
    font=("Arial", 16, "bold")
)
account_label.pack(pady=5)

register_btn = ctk.CTkButton(
    login_page,
    text="Create New Account",
    width=220,
    height=40,
    fg_color="green",
    hover_color="darkgreen",
    font=("Arial", 16, "bold"),
    command=register
)
register_btn.pack(pady=10)

# ================= DASHBOARD =================

dashboard_frame = ctk.CTkFrame(app, fg_color="#EAF4FF")

welcome_label = ctk.CTkLabel(dashboard_frame, text="", font=("Arial", 24, "bold"))
welcome_label.pack(pady=15)

dashboard_label = ctk.CTkLabel(dashboard_frame, text="", font=("Arial", 17, "bold"))
dashboard_label.pack()

suggestion_label = ctk.CTkLabel(dashboard_frame, text="", font=("Arial", 16, "bold"), text_color="darkblue")
suggestion_label.pack(pady=10)

# ================= LOGOUT FUNCTION =================

def logout():

    dashboard_frame.pack_forget()

    login_page.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    email_entry.delete(0, "end")
    password_entry.delete(0, "end")

    messagebox.showinfo(
        "Logout",
        "Logged Out Successfully ✅"
    )

# ================= LOGOUT BUTTON =================

logout_btn = ctk.CTkButton(

    dashboard_frame,
    text="Logout",
    width=120,
    height=40,
    fg_color="red",
    hover_color="darkred",
    font=("Arial", 16, "bold"),
    command=logout

)

logout_btn.pack(pady=10)

top_frame = ctk.CTkFrame(dashboard_frame)
top_frame.pack(fill="x", padx=20, pady=15)

task_entry = ctk.CTkEntry(top_frame, placeholder_text="Enter Task", width=220)
task_entry.grid(row=0, column=0, padx=8, pady=10)

category_option = ctk.CTkOptionMenu(top_frame, values=["Work", "Study", "Personal"])
category_option.grid(row=0, column=1, padx=8)

priority_option = ctk.CTkOptionMenu(top_frame, values=["High", "Medium", "Low"])
priority_option.grid(row=0, column=2, padx=8)

add_btn = ctk.CTkButton(top_frame, text="Add Task", command=add_task)
add_btn.grid(row=0, column=3, padx=8)

calendar_frame = ctk.CTkFrame(dashboard_frame)
calendar_frame.pack(pady=10)

cal = Calendar(calendar_frame, selectmode="day")
cal.pack(padx=10, pady=10)

search_entry = ctk.CTkEntry(dashboard_frame, placeholder_text="Search Tasks", width=300)
search_entry.pack(pady=10)

search_btn = ctk.CTkButton(dashboard_frame, text="Search", command=load_tasks)
search_btn.pack()

task_frame = ctk.CTkScrollableFrame(dashboard_frame, width=900, height=250)
task_frame.pack(pady=20)

# ================= RUN =================

app.mainloop()                                                              