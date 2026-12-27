
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db

# BURGUNDY LUXURY THEME
DARK = "#51202D"
BURGUNDY = "#783B4A"
CREAM = "#F1E5D7"
WHITE = "#FFF8F0"
GOLD = "#C18B72"
TEXT = "#51202D"
RED = "#B85C5C"


def open_admin(parent):

    admin = tk.Toplevel(parent)
    admin.title("Admin Panel")
    admin.geometry("1100x700")
    admin.configure(bg=CREAM)
    admin.resizable(False, False)

    # TREEVIEW STYLE
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        background=WHITE,
        foreground=TEXT,
        rowheight=30,
        fieldbackground=WHITE,
        font=("Arial", 10)
    )

    style.configure(
        "Treeview.Heading",
        background=DARK,
        foreground=WHITE,
        font=("Arial", 10, "bold"),
        padding=8
    )

    style.map(
        "Treeview",
        background=[("selected", BURGUNDY)],
        foreground=[("selected", WHITE)]
    )

    # HEADER
    header = tk.Frame(admin, bg=DARK, height=75)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="ADMIN PANEL",
        font=("Arial", 25, "bold"),
        bg=DARK,
        fg=WHITE
    ).pack(pady=17)

    tk.Label(
        admin,
        text="Manage Job Listings",
        font=("Arial", 20, "bold"),
        bg=CREAM,
        fg=DARK
    ).pack(pady=8)

    # JOB FORM
    form = tk.Frame(
        admin,
        bg=WHITE,
        padx=15,
        pady=10,
        highlightbackground=GOLD,
        highlightthickness=1
    )
    form.pack(fill="x", padx=30, pady=5)

    entries = {}
    fields = ["Job Title", "Company", "Location", "Salary"]

    for i, field in enumerate(fields):

        tk.Label(
            form,
            text=field,
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 10, "bold")
        ).grid(row=0, column=i, padx=10, pady=4)

        entry = tk.Entry(
            form,
            font=("Arial", 11),
            width=22,
            bg="#FFFDF9",
            fg=TEXT,
            relief="solid",
            bd=1
        )
        entry.grid(row=1, column=i, padx=10, pady=5, ipady=5)

        entries[field] = entry

    # CLEAR ENTRIES
    def clear_entries():
        for entry in entries.values():
            entry.delete(0, tk.END)

    # JOB TABLE
    table_frame = tk.Frame(admin, bg=WHITE)

    columns = ("ID", "Title", "Company", "Location", "Salary")

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=9
    )

    widths = [70, 220, 200, 200, 180]

    for col, width in zip(columns, widths):
        tree.heading(col, text=col)
        tree.column(col, width=width, anchor="center")

    tree.pack(fill="both", expand=True, padx=10, pady=10)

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

    # CLEAR FORM
    def clear_form():

        clear_entries()

        for item in tree.selection():
            tree.selection_remove(item)

    # ADD JOB
    def add_job():

        title = entries["Job Title"].get().strip()
        company = entries["Company"].get().strip()
        location = entries["Location"].get().strip()
        salary = entries["Salary"].get().strip()

        if not title or not company or not location or not salary:
            messagebox.showwarning(
                "Missing Details",
                "Please fill all job details!",
                parent=admin
            )
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO jobs (title, company, location, salary)
            VALUES (?, ?, ?, ?)
        """, (title, company, location, salary))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Job Added Successfully!",
            parent=admin
        )

        clear_form()
        load_jobs()

    # SELECT JOB
    def select_job(event):

        selected = tree.selection()

        if selected:
            job = tree.item(selected[0], "values")

            clear_entries()

            entries["Job Title"].insert(0, job[1])
            entries["Company"].insert(0, job[2])
            entries["Location"].insert(0, job[3])
            entries["Salary"].insert(0, job[4])

    tree.bind("<<TreeviewSelect>>", select_job)

    # UPDATE JOB
    def update_job():

        selected = tree.selection()

        if not selected:
            messagebox.showwarning(
                "Select Job",
                "Please select a job to update!",
                parent=admin
            )
            return

        title = entries["Job Title"].get().strip()
        company = entries["Company"].get().strip()
        location = entries["Location"].get().strip()
        salary = entries["Salary"].get().strip()

        if not title or not company or not location or not salary:
            messagebox.showwarning(
                "Missing Details",
                "Please fill all job details!",
                parent=admin
            )
            return

        job_id = tree.item(selected[0], "values")[0]

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE jobs
            SET title=?, company=?, location=?, salary=?
            WHERE id=?
        """, (title, company, location, salary, job_id))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Job Updated Successfully!",
            parent=admin
        )

        clear_form()
        load_jobs()

    # DELETE JOB
    def delete_job():

        selected = tree.selection()

        if not selected:
            messagebox.showwarning(
                "Select Job",
                "Please select a job to delete!",
                parent=admin
            )
            return

        job = tree.item(selected[0], "values")
        job_id = job[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this job?",
            parent=admin
        )

        if confirm:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM applications WHERE job_id=?",
                (job_id,)
            )

            count = cursor.fetchone()[0]

            if count > 0:
                conn.close()

                messagebox.showwarning(
                    "Cannot Delete",
                    "This job has applications. It cannot be deleted.",
                    parent=admin
                )
                return

            cursor.execute(
                "DELETE FROM jobs WHERE id=?",
                (job_id,)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Job Deleted Successfully!",
                parent=admin
            )

            clear_form()
            load_jobs()

    # VIEW APPLICATIONS
    def view_applications():

        app_window = tk.Toplevel(admin)
        app_window.title("Job Applications")
        app_window.geometry("1050x600")
        app_window.configure(bg=CREAM)
        app_window.resizable(False, False)

        app_header = tk.Frame(app_window, bg=DARK, height=75)
        app_header.pack(fill="x")
        app_header.pack_propagate(False)

        tk.Label(
            app_header,
            text="ALL JOB APPLICATIONS",
            font=("Arial", 22, "bold"),
            bg=DARK,
            fg=WHITE
        ).pack(pady=18)

        app_frame = tk.Frame(app_window, bg=WHITE)
        app_frame.pack(fill="both", expand=True, padx=25, pady=15)

        app_columns = (
            "Application ID",
            "User Name",
            "User Email",
            "Job Title",
            "Company",
            "Status"
        )

        app_tree = ttk.Treeview(
            app_frame,
            columns=app_columns,
            show="headings",
            height=12
        )

        for col in app_columns:
            app_tree.heading(col, text=col)
            app_tree.column(col, width=160, anchor="center")

        app_tree.pack(fill="both", expand=True, padx=10, pady=10)

        def load_applications():

            for item in app_tree.get_children():
                app_tree.delete(item)

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT applications.id, users.name, users.email,
                       jobs.title, jobs.company, applications.status
                FROM applications
                JOIN users ON applications.user_id = users.id
                JOIN jobs ON applications.job_id = jobs.id
                ORDER BY applications.id DESC
            """)

            records = cursor.fetchall()
            conn.close()

            for record in records:
                app_tree.insert("", "end", values=record)

            if not records:
                messagebox.showinfo(
                    "No Applications",
                    "No job applications found.",
                    parent=app_window
                )

        # STATUS FRAME
        status_frame = tk.Frame(app_window, bg=CREAM)
        status_frame.pack(pady=8)

        tk.Label(
            status_frame,
            text="Select Status:",
            font=("Arial", 11, "bold"),
            bg=CREAM,
            fg=TEXT
        ).pack(side="left", padx=10)

        status_box = ttk.Combobox(
            status_frame,
            values=["Pending", "Accepted", "Rejected"],
            state="readonly",
            width=18,
            font=("Arial", 10)
        )

        status_box.set("Pending")
        status_box.pack(side="left", padx=10)

        def update_status():

            selected = app_tree.selection()

            if not selected:
                messagebox.showwarning(
                    "Select Application",
                    "Please select an application!",
                    parent=app_window
                )
                return

            application = app_tree.item(selected[0], "values")

            application_id = application[0]
            new_status = status_box.get()

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE applications SET status=? WHERE id=?",
                (new_status, application_id)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Application Status Updated Successfully!",
                parent=app_window
            )

            load_applications()

        tk.Button(
            status_frame,
            text="UPDATE STATUS",
            bg=DARK,
            fg=WHITE,
            font=("Arial", 10, "bold"),
            width=18,
            height=2,
            relief="flat",
            cursor="hand2",
            command=update_status
        ).pack(side="left", padx=10)

        load_applications()

        tk.Button(
            app_window,
            text="CLOSE",
            bg=RED,
            fg=WHITE,
            font=("Arial", 11, "bold"),
            width=15,
            relief="flat",
            cursor="hand2",
            command=app_window.destroy
        ).pack(pady=8)

    # ==================================
    # ADMIN ACTION BUTTONS - VISIBLE
    # ==================================

    button_frame = tk.Frame(admin, bg=CREAM)
    button_frame.pack(fill="x", padx=25, pady=10)

    buttons = [
        ("ADD JOB", DARK, add_job),
        ("UPDATE JOB", BURGUNDY, update_job),
        ("DELETE JOB", RED, delete_job),
        ("VIEW APPLICATIONS", "#8A617A", view_applications),
        ("CLEAR", GOLD, clear_form),
        ("CLOSE", "#665B59", admin.destroy)
    ]

    for i, (text, color, command) in enumerate(buttons):

        tk.Button(
            button_frame,
            text=text,
            bg=color,
            fg=WHITE,
            activebackground=DARK,
            activeforeground=WHITE,
            font=("Arial", 10, "bold"),
            width=17,
            height=2,
            relief="flat",
            cursor="hand2",
            command=command
        ).grid(row=0, column=i, padx=4, pady=5)

    # TABLE PACKED AFTER BUTTONS
    table_frame.pack(
        padx=30,
        pady=5,
        fill="both",
        expand=True
    )

    load_jobs()
