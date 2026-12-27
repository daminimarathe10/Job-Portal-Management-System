
import tkinter as tk
from tkinter import messagebox
from database import connect_db
import hashlib
import re


def open_register(parent):

    # BURGUNDY LUXURY THEME
    DARK = "#51202D"
    BURGUNDY = "#783B4A"
    CREAM = "#F1E5D7"
    WHITE = "#FFF8F0"
    GOLD = "#C18B72"
    TEXT = "#51202D"
    MUTED = "#8A7470"

    window = tk.Toplevel(parent)
    window.title("User Registration")
    window.geometry("550x700")
    window.configure(bg=CREAM)
    window.resizable(False, False)

    # Header
    header = tk.Frame(window, bg=DARK, height=95)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="CREATE YOUR ACCOUNT",
        font=("Arial", 21, "bold"),
        bg=DARK,
        fg=WHITE
    ).pack(pady=29)

    # Registration Form
    form = tk.Frame(
        window,
        bg=WHITE,
        padx=40,
        pady=25,
        highlightbackground=GOLD,
        highlightthickness=2
    )
    form.pack(padx=35, pady=22, fill="both", expand=True)

    tk.Label(
        form,
        text="Register Now",
        font=("Arial", 23, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=(0, 15))

    tk.Frame(
        form,
        bg=GOLD,
        height=3,
        width=75
    ).pack(pady=(0, 12))

    def create_field(label_text, show=None):

        tk.Label(
            form,
            text=label_text,
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=TEXT
        ).pack(anchor="w", pady=(7, 4))

        entry = tk.Entry(
            form,
            font=("Arial", 12),
            width=35,
            relief="solid",
            bd=1,
            bg="#FFFFFF",
            fg=TEXT,
            insertbackground=DARK,
            show=show
        )
        entry.pack(ipady=7, fill="x")

        return entry

    name_entry = create_field("Full Name")
    email_entry = create_field("Email Address")
    password_entry = create_field("Password", show="*")
    mobile_entry = create_field("Mobile Number")

    # Register Function
    def register_user():

        name = name_entry.get().strip()
        email = email_entry.get().strip().lower()
        password = password_entry.get()
        mobile = mobile_entry.get().strip()

        if not all([name, email, password, mobile]):
            messagebox.showerror("Error", "All fields are required!")
            return

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            messagebox.showerror("Error", "Enter a valid email!")
            return

        if len(password) < 6:
            messagebox.showerror(
                "Error", "Password must contain at least 6 characters!"
            )
            return

        if not mobile.isdigit() or len(mobile) != 10:
            messagebox.showerror(
                "Error", "Mobile number must contain 10 digits!"
            )
            return

        hashed_password = hashlib.sha256(
            password.encode()
        ).hexdigest()

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO users (name, email, password, mobile)
                VALUES (?, ?, ?, ?)
            """, (name, email, hashed_password, mobile))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Registration Successful!"
            )

            window.destroy()

        except Exception as e:
            messagebox.showerror(
                "Registration Error",
                "Email already registered or database error."
            )

    # Register Button
    register_btn = tk.Button(
        form,
        text="REGISTER",
        font=("Arial", 12, "bold"),
        bg=BURGUNDY,
        fg="white",
        activebackground=DARK,
        activeforeground="white",
        width=25,
        height=2,
        relief="flat",
        cursor="hand2",
        command=register_user
    )
    register_btn.pack(pady=22)

    register_btn.bind(
        "<Enter>",
        lambda e: register_btn.config(bg=DARK)
    )
    register_btn.bind(
        "<Leave>",
        lambda e: register_btn.config(bg=BURGUNDY)
    )

    tk.Label(
        form,
        text="Join our Job Portal Today!",
        font=("Arial", 10),
        bg=WHITE,
        fg=MUTED
    ).pack()
