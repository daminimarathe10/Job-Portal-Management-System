
import tkinter as tk
from tkinter import messagebox
from database import connect_db, hash_password
from admin import open_admin


# BURGUNDY LUXURY THEME
DARK = "#51202D"
BURGUNDY = "#783B4A"
CREAM = "#F1E5D7"
WHITE = "#FFF8F0"
GOLD = "#C18B72"
TEXT = "#51202D"
MUTED = "#8A7470"


def open_admin_login(parent):

    login = tk.Toplevel(parent)
    login.title("Admin Login")
    login.geometry("500x500")
    login.configure(bg=CREAM)
    login.resizable(False, False)

    # Header
    header = tk.Frame(login, bg=DARK, height=110)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="ADMIN PORTAL",
        font=("Arial", 23, "bold"),
        bg=DARK,
        fg=WHITE
    ).pack(pady=(22, 5))

    tk.Label(
        header,
        text="Secure Administrator Login",
        font=("Arial", 10),
        bg=DARK,
        fg="#E9C9B8"
    ).pack()

    # Login Form
    form = tk.Frame(
        login,
        bg=WHITE,
        highlightbackground=GOLD,
        highlightthickness=1
    )
    form.pack(padx=45, pady=30, fill="both", expand=True)

    tk.Label(
        form,
        text="Welcome Back!",
        font=("Arial", 19, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=(25, 5))

    tk.Label(
        form,
        text="Login to manage the Job Portal",
        font=("Arial", 10),
        bg=WHITE,
        fg=MUTED
    ).pack(pady=(0, 20))

    tk.Label(
        form,
        text="Username",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w", padx=35)

    username_entry = tk.Entry(
        form,
        font=("Arial", 12),
        width=30,
        bg="#FFFDF9",
        fg=TEXT,
        relief="solid",
        bd=1
    )
    username_entry.pack(pady=(7, 15), ipady=6)

    tk.Label(
        form,
        text="Password",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w", padx=35)

    password_entry = tk.Entry(
        form,
        font=("Arial", 12),
        width=30,
        show="*",
        bg="#FFFDF9",
        fg=TEXT,
        relief="solid",
        bd=1
    )
    password_entry.pack(pady=(7, 20), ipady=6)

    # Login Function
    def login_admin():

        username = username_entry.get().strip()
        password = password_entry.get()

        if username == "" or password == "":
            messagebox.showwarning(
                "Warning",
                "Please enter username and password",
                parent=login
            )
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id FROM admins WHERE username=? AND password=?",
            (username, hash_password(password))
        )

        admin = cursor.fetchone()
        conn.close()

        if admin:
            messagebox.showinfo(
                "Success",
                "Admin Login Successful!",
                parent=login
            )
            login.destroy()
            open_admin(parent)

        else:
            messagebox.showerror(
                "Error",
                "Invalid Username or Password",
                parent=login
            )

    # Login Button
    def on_enter(event):
        login_btn.config(bg=BURGUNDY)

    def on_leave(event):
        login_btn.config(bg=DARK)

    login_btn = tk.Button(
        form,
        text="LOGIN",
        font=("Arial", 12, "bold"),
        bg=DARK,
        fg=WHITE,
        activebackground=BURGUNDY,
        activeforeground=WHITE,
        width=22,
        height=2,
        relief="flat",
        cursor="hand2",
        command=login_admin
    )
    login_btn.pack(pady=(0, 20))

    login_btn.bind("<Enter>", on_enter)
    login_btn.bind("<Leave>", on_leave)

    username_entry.focus()
