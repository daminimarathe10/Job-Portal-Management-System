
from register import open_register
from login import open_login
from admin_login import open_admin_login
import tkinter as tk

# BURGUNDY LUXURY THEME
DARK = "#51202D"
GREEN = "#783B4A"
CREAM = "#F1E5D7"
WHITE = "#FFF8F0"
GOLD = "#C18B72"
TEXT = "#51202D"
MUTED = "#8A7470"

# Main Window
root = tk.Tk()
root.title("Job Portal Management System")
root.geometry("1100x700")
root.configure(bg=CREAM)
root.resizable(False, False)

# Header
header = tk.Frame(root, bg=DARK, height=110)
header.pack(fill="x")
header.pack_propagate(False)

title = tk.Label(
    header,
    text="JOB PORTAL",
    font=("Arial", 27, "bold"),
    bg=DARK,
    fg=WHITE
)
title.pack(pady=(18, 0))

tagline = tk.Label(
    header,
    text="CAREER CONNECT  |  YOUR FUTURE STARTS HERE",
    font=("Arial", 10, "bold"),
    bg=DARK,
    fg="#E8C7B8"
)
tagline.pack(pady=5)

# Main Background
main = tk.Frame(root, bg=CREAM)
main.pack(fill="both", expand=True)

# Welcome Card
card = tk.Frame(
    main,
    bg=WHITE,
    highlightbackground=GOLD,
    highlightthickness=2
)
card.place(
    relx=0.5,
    rely=0.48,
    anchor="center",
    width=850,
    height=410
)

# Welcome Heading
welcome = tk.Label(
    card,
    text="Welcome to Job Portal",
    font=("Arial", 30, "bold"),
    bg=WHITE,
    fg=DARK
)
welcome.pack(pady=(55, 12))

# Subtitle
subtitle = tk.Label(
    card,
    text="Discover opportunities. Build your career.",
    font=("Arial", 15),
    bg=WHITE,
    fg=MUTED
)
subtitle.pack(pady=5)

# Rose Gold Divider
divider = tk.Frame(
    card,
    bg=GOLD,
    height=3,
    width=100
)
divider.pack(pady=22)

# Description
description = tk.Label(
    card,
    text="Your next career opportunity is just one step away.",
    font=("Arial", 12),
    bg=WHITE,
    fg=TEXT
)
description.pack(pady=5)

# Button Frame
button_frame = tk.Frame(card, bg=WHITE)
button_frame.pack(pady=35)

# Button Hover Effect
def add_hover(button, normal, hover):
    button.bind(
        "<Enter>",
        lambda event: button.config(bg=hover)
    )
    button.bind(
        "<Leave>",
        lambda event: button.config(bg=normal)
    )

# Register Button
register_btn = tk.Button(
    button_frame,
    text="REGISTER",
    font=("Arial", 12, "bold"),
    bg=GREEN,
    fg="white",
    activebackground=DARK,
    activeforeground="white",
    width=17,
    height=2,
    relief="flat",
    cursor="hand2",
    command=lambda: open_register(root)
)
register_btn.grid(row=0, column=0, padx=12)

add_hover(register_btn, GREEN, "#51202D")

# User Login Button
login_btn = tk.Button(
    button_frame,
    text="USER LOGIN",
    font=("Arial", 12, "bold"),
    bg=DARK,
    fg="white",
    activebackground=GOLD,
    activeforeground="white",
    width=17,
    height=2,
    relief="flat",
    cursor="hand2",
    command=lambda: open_login(root)
)
login_btn.grid(row=0, column=1, padx=12)

add_hover(login_btn, DARK, "#783B4A")

# Admin Login Button
admin_btn = tk.Button(
    button_frame,
    text="ADMIN LOGIN",
    font=("Arial", 12, "bold"),
    bg=GOLD,
    fg="white",
    activebackground=DARK,
    activeforeground="white",
    width=17,
    height=2,
    relief="flat",
    cursor="hand2",
    command=lambda: open_admin_login(root)
)
admin_btn.grid(row=0, column=2, padx=12)

add_hover(admin_btn, GOLD, "#A87560")

# Footer
footer = tk.Label(
    root,
    text="Developed using Python | Tkinter | SQLite",
    font=("Arial", 10),
    bg=CREAM,
    fg=MUTED
)
footer.pack(side="bottom", pady=15)

# Run Application
root.mainloop()
