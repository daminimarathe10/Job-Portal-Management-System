
import tkinter as tk
from tkinter import messagebox
from database import connect_db
from dashboard import open_dashboard
import hashlib


def open_login(parent):

    # BURGUNDY LUXURY THEME
    DARK = "#51202D"
    BURGUNDY = "#783B4A"
    CREAM = "#F1E5D7"
    WHITE = "#FFF8F0"
    GOLD = "#C18B72"
    TEXT = "#51202D"
    MUTED = "#8A7470"

    window = tk.Toplevel(parent)
    window.title("User Login")
    window.geometry("500x650")
    window.configure(bg=CREAM)
    window.resizable(False, False)

    # Header
    header = tk.Frame(window, bg=DARK, height=85)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="USER LOGIN",
        font=("Arial", 22, "bold"),
        bg=DARK,
        fg=WHITE
    ).pack(pady=25)

    # Login Form
    form = tk.Frame(
        window,
        bg=WHITE,
        padx=40,
        pady=25,
        highlightbackground=GOLD,
        highlightthickness=2
    )
    form.pack(padx=35, pady=25, fill="both", expand=True)

    tk.Label(
        form,
        text="Welcome Back!",
        font=("Arial", 24, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=(15, 20))

    tk.Frame(
        form,
        bg=GOLD,
        height=3,
        width=75
    ).pack(pady=(0, 15))

    # Email
    tk.Label(
        form,
        text="Email Address",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w", pady=(10, 5))

    email_entry = tk.Entry(
        form,
        font=("Arial", 12),
        relief="solid",
        bd=1,
        bg="white",
        fg=TEXT
    )
    email_entry.pack(fill="x", ipady=8)

    # Password
    tk.Label(
        form,
        text="Password",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w", pady=(18, 5))

    password_entry = tk.Entry(
        form,
        font=("Arial", 12),
        show="*",
        relief="solid",
        bd=1,
        bg="white",
        fg=TEXT
    )
    password_entry.pack(fill="x", ipady=8)

    # Login Function
    def login_user():

        email = email_entry.get().strip().lower()
        password = password_entry.get()

        if not email or not password:
            messagebox.showerror(
                "Error", "Please enter email and password!",
                parent=window
            )
            return

        hashed_password = hashlib.sha256(
            password.encode()
        ).hexdigest()

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, name FROM users WHERE email=? AND password=?",
            (email, hashed_password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            messagebox.showinfo(
                "Login Successful",
                f"Welcome {user[1]}!",
                parent=window
            )

            window.destroy()
            open_dashboard(parent, user[0], user[1])

        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid Email or Password!",
                parent=window
            )

    # Login Button
    login_btn = tk.Button(
        form,
        text="LOGIN",
        font=("Arial", 12, "bold"),
        bg=BURGUNDY,
        fg="white",
        activebackground=DARK,
        activeforeground="white",
        width=25,
        height=2,
        relief="flat",
        cursor="hand2",
        command=login_user
    )
    login_btn.pack(pady=25)

    login_btn.bind(
        "<Enter>",
        lambda e: login_btn.config(bg=DARK)
    )
    login_btn.bind(
        "<Leave>",
        lambda e: login_btn.config(bg=BURGUNDY)
    )

    # Forgot Password Function
    def forgot_password():

        reset_window = tk.Toplevel(window)
        reset_window.title("Forgot Password")
        reset_window.geometry("400x460")
        reset_window.configure(bg=CREAM)
        reset_window.resizable(False, False)

        tk.Label(
            reset_window,
            text="RESET PASSWORD",
            font=("Arial", 20, "bold"),
            bg=DARK,
            fg=WHITE,
            pady=18
        ).pack(fill="x")

        reset_form = tk.Frame(
            reset_window,
            bg=WHITE,
            padx=25,
            pady=20,
            highlightbackground=GOLD,
            highlightthickness=2
        )
        reset_form.pack(padx=20, pady=20, fill="both", expand=True)

        tk.Label(
            reset_form,
            text="Registered Email",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=TEXT
        ).pack(anchor="w", pady=5)

        reset_email = tk.Entry(
            reset_form,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )
        reset_email.pack(fill="x", ipady=6)

        tk.Label(
            reset_form,
            text="New Password",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=TEXT
        ).pack(anchor="w", pady=(12, 5))

        new_password = tk.Entry(
            reset_form,
            font=("Arial", 11),
            show="*",
            relief="solid",
            bd=1
        )
        new_password.pack(fill="x", ipady=6)

        tk.Label(
            reset_form,
            text="Confirm Password",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=TEXT
        ).pack(anchor="w", pady=(12, 5))

        confirm_password = tk.Entry(
            reset_form,
            font=("Arial", 11),
            show="*",
            relief="solid",
            bd=1
        )
        confirm_password.pack(fill="x", ipady=6)

        # Reset Password
        def reset_password():

            email = reset_email.get().strip().lower()
            password = new_password.get()
            confirm = confirm_password.get()

            if not email or not password or not confirm:
                messagebox.showwarning(
                    "Missing Details",
                    "Please fill all fields!",
                    parent=reset_window
                )
                return

            if password != confirm:
                messagebox.showerror(
                    "Password Error",
                    "Passwords do not match!",
                    parent=reset_window
                )
                return

            if len(password) < 6:
                messagebox.showwarning(
                    "Weak Password",
                    "Password must contain at least 6 characters!",
                    parent=reset_window
                )
                return

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT id FROM users WHERE email=?",
                (email,)
            )

            user = cursor.fetchone()

            if not user:
                conn.close()
                messagebox.showerror(
                    "Email Not Found",
                    "This email is not registered!",
                    parent=reset_window
                )
                return

            hashed_password = hashlib.sha256(
                password.encode()
            ).hexdigest()

            cursor.execute(
                "UPDATE users SET password=? WHERE email=?",
                (hashed_password, email)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Password Reset Successfully! Please Login.",
                parent=reset_window
            )

            reset_window.destroy()

        reset_btn = tk.Button(
            reset_form,
            text="RESET PASSWORD",
            bg=BURGUNDY,
            fg="white",
            activebackground=DARK,
            activeforeground="white",
            font=("Arial", 11, "bold"),
            height=2,
            relief="flat",
            cursor="hand2",
            command=reset_password
        )
        reset_btn.pack(fill="x", pady=20)

    # Forgot Password Button
    tk.Button(
        form,
        text="Forgot Password?",
        font=("Arial", 10, "underline"),
        bg=WHITE,
        fg=BURGUNDY,
        activebackground=WHITE,
        bd=0,
        cursor="hand2",
        command=forgot_password
    ).pack(pady=5)

    # Footer
    tk.Label(
        form,
        text="Welcome to Job Portal",
        font=("Arial", 10),
        bg=WHITE,
        fg=MUTED
    ).pack(pady=10)
