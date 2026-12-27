import sqlite3

conn = sqlite3.connect("job_portal.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM jobs")

if cursor.fetchone()[0] == 0:

    jobs = [
        ("Python Developer", "TCS", "Pune", "3-5 LPA",
         "Python programming job"),

        ("Data Analyst", "Infosys", "Mumbai", "4-6 LPA",
         "Data analysis and reporting"),

        ("Web Developer", "Wipro", "Nashik", "3-4 LPA",
         "HTML CSS and JavaScript"),

        ("Software Tester", "Capgemini", "Pune", "3-5 LPA",
         "Software testing job"),

        ("Java Developer", "Accenture", "Mumbai", "4-6 LPA",
         "Java programming job")
    ]

    cursor.executemany("""
        INSERT INTO jobs
        (title, company, location, salary, description)
        VALUES (?, ?, ?, ?, ?)
    """, jobs)

    conn.commit()
    print("Jobs Added Successfully!")

else:
    print("Jobs Already Exist!")

conn.close()