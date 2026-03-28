from config.db import get_db

# ---------------- USERS ----------------

def register_user(email, password, role):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (email, password, role) VALUES (?, ?, ?)",
        (email, password, role)
    )

    conn.commit()
    conn.close()


def login_user(email, password, role):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=? AND role=?",
        (email, password, role)
    )

    user = cursor.fetchone()
    conn.close()
    return user


# ---------------- COMPANY ----------------

def add_company(name, role, salary, cgpa, eligibility):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO companies (name, role, salary, cgpa, eligibility)
        VALUES (?, ?, ?, ?, ?)
    """, (name, role, salary, cgpa, eligibility))

    conn.commit()
    conn.close()


def get_companies():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM companies")
    data = cursor.fetchall()

    conn.close()
    return data