
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


def open_dashboard(parent, user_id, name):

    dashboard = tk.Toplevel(parent)
    dashboard.title("Job Portal - User Dashboard")
    dashboard.geometry("1200x760")
    dashboard.configure(bg="#F1E5D7")
    dashboard.resizable(True, True)

    DARK = "#51202D"
    GREEN = "#783B4A"
    LIGHT = "#F1E5D7"
    WHITE = "#FFF8F0"
    TEXT = "#51202D"
    MUTED = "#8A7470"
    GOLD = "#C18B72"
    RED = "#B85C5C"

    # TABLE STYLE
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        background=WHITE,
        foreground=TEXT,
        rowheight=35,
        fieldbackground=WHITE,
        font=("Arial", 10)
    )

    style.configure(
        "Treeview.Heading",
        background=DARK,
        foreground=WHITE,
        font=("Arial", 10, "bold"),
        padding=10
    )

    style.map(
        "Treeview",
        background=[("selected", GREEN)],
        foreground=[("selected", WHITE)]
    )

    # MAIN LAYOUT
    sidebar = tk.Frame(dashboard, bg=DARK, width=210)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    content = tk.Frame(dashboard, bg=LIGHT)
    content.pack(side="right", fill="both", expand=True)

    # SIDEBAR
    tk.Label(
        sidebar,
        text="JOB PORTAL",
        font=("Arial", 21, "bold"),
        bg=DARK,
        fg=WHITE
    ).pack(pady=(35, 5))

    tk.Label(
        sidebar,
        text="CAREER CONNECT",
        font=("Arial", 9, "bold"),
        bg=DARK,
        fg="#E8C7B8"
    ).pack(pady=(0, 40))

    # HEADER
    topbar = tk.Frame(content, bg=WHITE, height=75)
    topbar.pack(fill="x")
    topbar.pack_propagate(False)

    tk.Label(
        topbar,
        text="User Dashboard",
        font=("Arial", 19, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(side="left", padx=30, pady=20)

    tk.Label(
        topbar,
        text=f"Welcome, {name}",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=GREEN
    ).pack(side="right", padx=25)

    # PAGE
    page = tk.Frame(content, bg=LIGHT)
    page.pack(fill="both", expand=True, padx=25, pady=15)

    tk.Label(
        page,
        text="Find Your Next Opportunity",
        font=("Arial", 23, "bold"),
        bg=LIGHT,
        fg=DARK
    ).pack(anchor="w")

    tk.Label(
        page,
        text="Explore jobs and take the next step in your career.",
        font=("Arial", 11),
        bg=LIGHT,
        fg=MUTED
    ).pack(anchor="w", pady=(5, 12))

    # STATISTICS
    stats_frame = tk.Frame(page, bg=LIGHT)
    stats_frame.pack(fill="x", pady=(0, 15))

    def get_statistics():

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM jobs")
        total = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM applications WHERE user_id=?",
            (user_id,)
        )
        applied = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*) FROM applications
            WHERE user_id=? AND status='Pending'
        """, (user_id,))

        pending = cursor.fetchone()[0]
        conn.close()

        return total, applied, pending

    def stat_card(title, value, color):

        card = tk.Frame(
            stats_frame,
            bg=WHITE,
            padx=18,
            pady=12,
            highlightbackground=GOLD,
            highlightthickness=1
        )

        card.pack(side="left", fill="both", expand=True, padx=6)

        tk.Label(
            card,
            text=title,
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=MUTED
        ).pack(anchor="w")

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 23, "bold"),
            bg=WHITE,
            fg=color
        ).pack(anchor="w", pady=4)

    def refresh_statistics():

        for widget in stats_frame.winfo_children():
            widget.destroy()

        total, applied, pending = get_statistics()

        stat_card("AVAILABLE JOBS", total, GREEN)
        stat_card("MY APPLICATIONS", applied, DARK)
        stat_card("PENDING", pending, GOLD)

    refresh_statistics()

    # JOB HEADING
    tk.Label(
        page,
        text="Explore Available Jobs",
        font=("Arial", 17, "bold"),
        bg=LIGHT,
        fg=DARK
    ).pack(anchor="w", pady=(0, 10))

    # SEARCH FRAME
    search_frame = tk.Frame(page, bg=WHITE, padx=12, pady=12)
    search_frame.pack(fill="x", pady=(0, 12))

    search_entry = tk.Entry(
        search_frame,
        font=("Arial", 10),
        width=25,
        relief="solid",
        bd=1
    )
    search_entry.pack(side="left", padx=5, ipady=7)

    search_entry.insert(0, "Search Job / Company")

    location_entry = tk.Entry(
        search_frame,
        font=("Arial", 10),
        width=18,
        relief="solid",
        bd=1
    )
    location_entry.pack(side="left", padx=5, ipady=7)

    location_entry.insert(0, "Enter Location")

    # BUTTON DESIGN
    def make_button(parent, text, color, command, width=14):

        btn = tk.Button(
            parent,
            text=text,
            font=("Arial", 9, "bold"),
            bg=color,
            fg=WHITE,
            activebackground=DARK,
            activeforeground=WHITE,
            width=width,
            pady=9,
            bd=0,
            cursor="hand2",
            command=command
        )

        btn.bind(
            "<Enter>",
            lambda e: btn.config(bg=DARK)
        )

        btn.bind(
            "<Leave>",
            lambda e: btn.config(bg=color)
        )

        return btn

    # JOB TABLE
    table_frame = tk.Frame(page, bg=WHITE, padx=10, pady=10)
    table_frame.pack(fill="both", expand=True)

    columns = ("ID", "Title", "Company", "Location", "Salary")

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=8
    )

    widths = {
        "ID": 55,
        "Title": 180,
        "Company": 160,
        "Location": 150,
        "Salary": 130
    }

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=widths[col], anchor="center")

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )

    tree.configure(yscrollcommand=scrollbar.set)

    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # LOAD JOBS
    def load_jobs():

        for item in tree.get_children():
            tree.delete(item)

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, title, company, location, salary FROM jobs"
        )

        jobs = cursor.fetchall()
        conn.close()

        for job in jobs:
            tree.insert("", "end", values=job)

    # SEARCH JOBS
    def search_jobs():

        keyword = search_entry.get().strip()
        location = location_entry.get().strip()

        if keyword == "Search Job / Company":
            keyword = ""

        if location == "Enter Location":
            location = ""

        for item in tree.get_children():
            tree.delete(item)

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, title, company, location, salary
            FROM jobs
            WHERE (title LIKE ? OR company LIKE ?)
            AND location LIKE ?
        """, (
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + location + "%"
        ))

        jobs = cursor.fetchall()
        conn.close()

        for job in jobs:
            tree.insert("", "end", values=job)

        if not jobs:
            messagebox.showinfo(
                "No Jobs Found",
                "No matching jobs found!",
                parent=dashboard
            )

    # RESET SEARCH
    def reset_search():

        search_entry.delete(0, tk.END)
        location_entry.delete(0, tk.END)

        search_entry.insert(0, "Search Job / Company")
        location_entry.insert(0, "Enter Location")

        load_jobs()

    # APPLY JOB
    def apply_job():

        selected = tree.selection()

        if not selected:
            messagebox.showwarning(
                "Select Job",
                "Please select a job first!",
                parent=dashboard
            )
            return

        job = tree.item(selected[0], "values")
        job_id = job[0]

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id FROM applications
            WHERE user_id=? AND job_id=?
        """, (user_id, job_id))

        existing = cursor.fetchone()

        if existing:

            conn.close()

            messagebox.showwarning(
                "Already Applied",
                "You have already applied for this job!",
                parent=dashboard
            )
            return

        cursor.execute("""
            INSERT INTO applications (user_id, job_id)
            VALUES (?, ?)
        """, (user_id, job_id))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Job Application Submitted Successfully!",
            parent=dashboard
        )

        refresh_statistics()

    # MY APPLICATIONS
    def my_applications():

        app_window = tk.Toplevel(dashboard)
        app_window.title("My Applications")
        app_window.geometry("850x500")
        app_window.configure(bg=LIGHT)

        tk.Label(
            app_window,
            text="MY APPLICATIONS",
            font=("Arial", 21, "bold"),
            bg=DARK,
            fg=WHITE,
            pady=18
        ).pack(fill="x")

        app_frame = tk.Frame(app_window, bg=WHITE, padx=12, pady=12)
        app_frame.pack(fill="both", expand=True, padx=25, pady=15)

        app_columns = ("Job Title", "Company", "Location", "Status")

        app_tree = ttk.Treeview(
            app_frame,
            columns=app_columns,
            show="headings",
            height=10
        )

        for col in app_columns:
            app_tree.heading(col, text=col)
            app_tree.column(col, width=180, anchor="center")

        app_tree.pack(fill="both", expand=True)

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT jobs.title, jobs.company,
                   jobs.location, applications.status
            FROM applications
            JOIN jobs ON applications.job_id = jobs.id
            WHERE applications.user_id = ?
        """, (user_id,))

        records = cursor.fetchall()
        conn.close()

        for record in records:
            app_tree.insert("", "end", values=record)

        if not records:
            messagebox.showinfo(
                "No Applications",
                "You have not applied for any jobs yet.",
                parent=app_window
            )

        make_button(
            app_window,
            "CLOSE",
            RED,
            app_window.destroy,
            15
        ).pack(pady=10)

    # SEARCH BUTTONS
    make_button(
        search_frame, "SEARCH", GREEN, search_jobs
    ).pack(side="left", padx=5)

    make_button(
        search_frame, "RESET", MUTED, reset_search
    ).pack(side="left", padx=5)

    # ACTION BUTTONS - ALWAYS VISIBLE
    action_frame = tk.Frame(page, bg=LIGHT)
    action_frame.pack(fill="x", pady=12)

    make_button(
        action_frame,
        "APPLY FOR JOB",
        GREEN,
        apply_job,
        20
    ).pack(side="left", padx=(0, 12))

    make_button(
        action_frame,
        "MY APPLICATIONS",
        DARK,
        my_applications,
        20
    ).pack(side="left", padx=5)

    # SIDEBAR BUTTONS
    def sidebar_button(title, command):

        btn = tk.Button(
            sidebar,
            text=title,
            font=("Arial", 11, "bold"),
            bg=DARK,
            fg=WHITE,
            activebackground=GREEN,
            activeforeground=WHITE,
            bd=0,
            anchor="w",
            padx=22,
            pady=15,
            cursor="hand2",
            command=command
        )

        btn.pack(fill="x", padx=8, pady=4)

        btn.bind(
            "<Enter>",
            lambda e: btn.config(bg=GREEN)
        )

        btn.bind(
            "<Leave>",
            lambda e: btn.config(bg=DARK)
        )

    sidebar_button("Dashboard", load_jobs)
    sidebar_button("Available Jobs", load_jobs)
    sidebar_button("My Applications", my_applications)
    sidebar_button("Refresh", lambda: (
        load_jobs(),
        refresh_statistics()
    ))

    tk.Frame(sidebar, bg=GOLD, height=1).pack(
        fill="x", padx=18, pady=20
    )

    sidebar_button("Logout", dashboard.destroy)

    # INITIAL LOAD
    load_jobs()
