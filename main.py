import tkinter as tk
from tkinter import messagebox, simpledialog
from face_recognition_module import start_recognition, capture_student
import csv


USERNAME = "admin"
PASSWORD = "1234"

def open_main_window():
    root = tk.Tk()
    root.title("Face Attendance System")
    root.geometry("400x350")
    root.configure(bg="black")

    def start_system():
        start_recognition()

    def add_student():
        name = simpledialog.askstring("Input", "Enter Student Name:")
        if name:
            capture_student(name)
            messagebox.showinfo("Success", f"{name} added!")

    def show_dashboard():
        dashboard = tk.Toplevel(root)
        dashboard.title("Attendance")
        dashboard.geometry("400x300")

        try:
            with open("attendance.csv", "r") as f:
                reader = csv.reader(f)
                for i, row in enumerate(reader):
                    for j, val in enumerate(row):
                        tk.Label(dashboard, text=val, borderwidth=1,
                                 relief="solid", width=15).grid(row=i, column=j)
        except:
            messagebox.showerror("Error", "No attendance file found")

    tk.Label(root, text="Smart Attendance System",
             font=("Arial", 16, "bold"),
             fg="white", bg="black").pack(pady=20)

    tk.Button(root, text="Start Attendance", bg="green", fg="white",
              command=start_system).pack(pady=10)

    tk.Button(root, text="Add Student", bg="blue", fg="white",
              command=add_student).pack(pady=10)

    tk.Button(root, text="View Attendance", bg="purple", fg="white",
              command=show_dashboard).pack(pady=10)

    tk.Button(root, text="Exit", bg="red", fg="white",
              command=root.quit).pack(pady=10)

    root.mainloop()

def login():
    user = username_entry.get()
    pwd = password_entry.get()

    if user == USERNAME and pwd == PASSWORD:
        messagebox.showinfo("Login", "Login Successful")
        login_window.destroy()
        open_main_window()
    else:
        messagebox.showerror("Login Failed", "Invalid Credentials")

login_window = tk.Tk()
login_window.title("Faculty Login")
login_window.geometry("300x250")
login_window.configure(bg="black")

tk.Label(login_window, text="Faculty Login",
         font=("Arial", 16, "bold"),
         fg="white", bg="black").pack(pady=20)

tk.Label(login_window, text="Username", fg="white", bg="black").pack()
username_entry = tk.Entry(login_window)
username_entry.pack()

tk.Label(login_window, text="Password", fg="white", bg="black").pack()
password_entry = tk.Entry(login_window, show="*")
password_entry.pack()

tk.Button(login_window, text="Login", bg="green", fg="white",
          command=login).pack(pady=15)

login_window.mainloop()