"""
Student Record Management System
"""

import mysql.connector
from mysql.connector import Error
import os

# ── DB CONFIG ─────────────────────────────────────────────
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",          # change to your MySQL user
    "password": "",              # change to your MySQL password
    "database": "student_record_db"
}


# ── CONNECTION ────────────────────────────────────────────
def get_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"\n[ERROR] Cannot connect to MySQL: {e}")
        print("Make sure MySQL is running and DB_CONFIG credentials are correct.")
        return None


# ── HELPERS ───────────────────────────────────────────────
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def separator():
    print("\n" + "─" * 58)

def print_table(headers, rows):
    """Pretty-print query results as a table."""
    if not rows:
        print("  (No records found)")
        return
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, val in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(val)))
    fmt = "  " + "  ".join(f"{{:<{w}}}" for w in col_widths)
    print(fmt.format(*headers))
    print("  " + "  ".join("─" * w for w in col_widths))
    for row in rows:
        print(fmt.format(*[str(v) if v is not None else "-" for v in row]))


# ════════════════════════════════════════════════════════
# STUDENT CRUD
# ════════════════════════════════════════════════════════

def add_student(conn):
    print("\n── ADD STUDENT ──────────────────────────────")
    name   = input("  Name        : ").strip()
    email  = input("  Email       : ").strip()
    phone  = input("  Phone       : ").strip()
    dob    = input("  Date of Birth (YYYY-MM-DD): ").strip()
    gender = input("  Gender (Male/Female/Other) : ").strip().capitalize()

    sql = """INSERT INTO Students (name, email, phone, dob, gender)
             VALUES (%s, %s, %s, %s, %s)"""
    try:
        cur = conn.cursor()
        cur.execute(sql, (name, email, phone, dob, gender))
        conn.commit()
        print(f"\n  ✅ Student '{name}' added. ID = {cur.lastrowid}")
    except Error as e:
        print(f"\n  ❌ Error: {e}")


def view_all_students(conn):
    print("\n── ALL STUDENTS ─────────────────────────────")
    sql = "SELECT student_id, name, email, phone, gender FROM Students ORDER BY student_id"
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    print_table(["ID", "Name", "Email", "Phone", "Gender"], rows)


def update_student(conn):
    print("\n── UPDATE STUDENT ───────────────────────────")
    view_all_students(conn)
    sid  = input("\n  Enter Student ID to update : ").strip()
    print("  What to update?")
    print("  1. Name  2. Email  3. Phone  4. Address")
    choice = input("  Choice: ").strip()
    field_map = {"1": "name", "2": "email", "3": "phone", "4": "address"}
    field = field_map.get(choice)
    if not field:
        print("  Invalid choice."); return
    new_val = input(f"  New {field}: ").strip()
    try:
        cur = conn.cursor()
        cur.execute(f"UPDATE Students SET {field} = %s WHERE student_id = %s", (new_val, sid))
        conn.commit()
        print(f"\n  ✅ Updated {field} for Student ID {sid}.")
    except Error as e:
        print(f"\n  ❌ Error: {e}")


def delete_student(conn):
    print("\n── DELETE STUDENT ───────────────────────────")
    view_all_students(conn)
    sid = input("\n  Enter Student ID to DELETE: ").strip()
    confirm = input(f"  Confirm delete Student ID {sid}? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("  Cancelled."); return
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM Students WHERE student_id = %s", (sid,))
        conn.commit()
        print(f"\n  ✅ Student ID {sid} deleted (CASCADE removes related marks/attendance).")
    except Error as e:
        print(f"\n  ❌ Error: {e}")


# ════════════════════════════════════════════════════════
# MARKS CRUD
# ════════════════════════════════════════════════════════

def add_marks(conn):
    print("\n── ADD / UPDATE MARKS ───────────────────────")
    view_all_students(conn)
    sid = input("\n  Student ID  : ").strip()
    # Show courses
    cur = conn.cursor()
    cur.execute("SELECT course_id, course_code, course_name FROM Courses")
    print_table(["ID", "Code", "Course Name"], cur.fetchall())
    cid    = input("  Course ID   : ").strip()
    marks  = input("  Marks (0-100): ").strip()
    edate  = input("  Exam Date (YYYY-MM-DD): ").strip()
    sql = """INSERT INTO Marks (student_id, course_id, marks_obtained, exam_date)
             VALUES (%s, %s, %s, %s)
             ON DUPLICATE KEY UPDATE marks_obtained = %s, exam_date = %s"""
    try:
        cur.execute(sql, (sid, cid, marks, edate, marks, edate))
        conn.commit()
        print("\n  ✅ Marks saved.")
    except Error as e:
        print(f"\n  ❌ Error: {e}")


# ════════════════════════════════════════════════════════
# JOIN QUERIES (interview-ready)
# ════════════════════════════════════════════════════════

def view_student_marksheet(conn):
    """JOIN: Students + Marks + Courses"""
    print("\n── STUDENT MARKSHEET (JOIN: 3 Tables) ───────")
    sql = """
        SELECT
            s.student_id,
            s.name          AS Student,
            c.course_code   AS Code,
            c.course_name   AS Course,
            m.marks_obtained AS Marks,
            m.max_marks     AS MaxMarks,
            ROUND(m.marks_obtained / m.max_marks * 100, 1) AS '%'
        FROM Students s
        JOIN Marks   m ON s.student_id = m.student_id
        JOIN Courses c ON m.course_id  = c.course_id
        ORDER BY s.student_id, c.course_id
    """
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    print_table(["SID", "Student", "Code", "Course", "Marks", "Max", "%"], rows)


def view_attendance_report(conn):
    """JOIN + computed column: attendance percentage"""
    print("\n── ATTENDANCE REPORT (JOIN + Computed %) ────")
    sql = """
        SELECT
            s.name AS Student,
            c.course_name AS Course,
            a.classes_attended AS Attended,
            a.total_classes    AS Total,
            ROUND(a.classes_attended / a.total_classes * 100, 1) AS 'Att%',
            CASE
                WHEN a.classes_attended / a.total_classes >= 0.75 THEN '✅ Eligible'
                ELSE '❌ Short'
            END AS Status
        FROM Attendance a
        JOIN Students s ON a.student_id = s.student_id
        JOIN Courses  c ON a.course_id  = c.course_id
        ORDER BY s.name
    """
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    print_table(["Student", "Course", "Attended", "Total", "Att%", "Status"], rows)


# ════════════════════════════════════════════════════════
# AGGREGATE REPORTS
# ════════════════════════════════════════════════════════

def aggregate_reports(conn):
    print("\n── AGGREGATE REPORTS ────────────────────────")
    cur = conn.cursor()

    # AVG marks per course
    print("\n  → Average Marks per Course (GROUP BY + AVG):")
    cur.execute("""
        SELECT c.course_name, COUNT(m.student_id) AS Students,
               ROUND(AVG(m.marks_obtained), 2) AS AvgMarks,
               MAX(m.marks_obtained) AS Highest,
               MIN(m.marks_obtained) AS Lowest
        FROM Marks m JOIN Courses c ON m.course_id = c.course_id
        GROUP BY c.course_id, c.course_name
        ORDER BY AvgMarks DESC
    """)
    print_table(["Course", "Students", "Avg Marks", "Highest", "Lowest"], cur.fetchall())

    # COUNT students per enrollment year
    print("\n  → Students Enrolled per Year (GROUP BY + COUNT):")
    cur.execute("""
        SELECT YEAR(enrolled_on) AS Year, COUNT(*) AS Total
        FROM Students GROUP BY YEAR(enrolled_on) ORDER BY Year
    """)
    print_table(["Year", "Total Students"], cur.fetchall())

    # Top scorer per course
    print("\n  → Top Scorer per Course (Subquery):")
    cur.execute("""
        SELECT c.course_name,
               s.name AS TopScorer,
               m.marks_obtained AS Marks
        FROM Marks m
        JOIN Students s ON m.student_id = s.student_id
        JOIN Courses  c ON m.course_id  = c.course_id
        WHERE m.marks_obtained = (
            SELECT MAX(m2.marks_obtained) FROM Marks m2
            WHERE m2.course_id = m.course_id
        )
        ORDER BY c.course_name
    """)
    print_table(["Course", "Top Scorer", "Marks"], cur.fetchall())


# ════════════════════════════════════════════════════════
# MENUS
# ════════════════════════════════════════════════════════

def student_menu(conn):
    while True:
        separator()
        print("  STUDENT MANAGEMENT")
        print("  1. Add Student")
        print("  2. View All Students")
        print("  3. Update Student")
        print("  4. Delete Student")
        print("  0. Back")
        separator()
        ch = input("  Choice: ").strip()
        if   ch == "1": add_student(conn)
        elif ch == "2": view_all_students(conn)
        elif ch == "3": update_student(conn)
        elif ch == "4": delete_student(conn)
        elif ch == "0": break
        else: print("  Invalid choice.")


def reports_menu(conn):
    while True:
        separator()
        print("  REPORTS")
        print("  1. Student Marksheet  (JOIN: Students + Marks + Courses)")
        print("  2. Attendance Report  (JOIN + Computed Column)")
        print("  3. Aggregate Reports  (AVG, COUNT, MAX, MIN, Subquery)")
        print("  0. Back")
        separator()
        ch = input("  Choice: ").strip()
        if   ch == "1": view_student_marksheet(conn)
        elif ch == "2": view_attendance_report(conn)
        elif ch == "3": aggregate_reports(conn)
        elif ch == "0": break
        else: print("  Invalid choice.")


def main_menu():
    conn = get_connection()
    if not conn:
        return

    print("\n" + "═" * 58)
    print("   STUDENT RECORD MANAGEMENT SYSTEM")
    print("   Shivaji College · University of Delhi")
    print("═" * 58)

    while True:
        separator()
        print("  MAIN MENU")
        print("  1. Student Management  (Add / View / Update / Delete)")
        print("  2. Add / Update Marks")
        print("  3. Reports & Analytics  (JOIN + Aggregate Queries)")
        print("  0. Exit")
        separator()
        ch = input("  Choice: ").strip()
        if   ch == "1": student_menu(conn)
        elif ch == "2": add_marks(conn)
        elif ch == "3": reports_menu(conn)
        elif ch == "0":
            print("\n  Goodbye!\n")
            break
        else:
            print("  Invalid choice. Try again.")

    conn.close()


if __name__ == "__main__":
    main_menu()
