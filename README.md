# 🗄️ Student Record Management System

A Python + MySQL command-line application for managing student academic records.  
Built with a **normalized relational database (3NF)** covering 4 inter-related tables.

**Academic Context:** DBMS Coursework · Shivaji College, University of Delhi  
**Grade Received: O (Outstanding — 10 GP)**

---

## 🗃️ Database Schema (3NF — 4 Tables)

```
Students ──┬── Marks ──── Courses
           └── Attendance ─────┘
```

| Table | Key Columns |
|---|---|
| `Students` | student_id (PK), name, email, phone, dob, gender |
| `Courses` | course_id (PK), course_name, course_code, credits, semester |
| `Marks` | mark_id (PK), student_id (FK), course_id (FK), marks_obtained |
| `Attendance` | attendance_id (PK), student_id (FK), course_id (FK), total/attended |

---

## ✨ Features

- ➕ **CRUD** — Add, View, Update, Delete students
- 📊 **JOIN Queries** — Marksheet from 3 tables in one query
- 📐 **Aggregate Reports** — AVG, MAX, MIN, COUNT per course
- 📋 **Attendance Report** — Computed attendance %, eligibility status
- 🔍 **Subquery** — Top scorer per course
- 🔑 Foreign keys, constraints, CASCADE delete enforced

---

## 🚀 Setup & Run

### Prerequisites
```bash
pip install mysql-connector-python
```

### 1. Create the Database
```bash
mysql -u root -p < schema.sql
```

### 2. Configure Credentials
Open `main.py` and update:
```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",       # your MySQL username
    "password": "yourpass",   # your MySQL password
    "database": "student_record_db"
}
```

### 3. Run
```bash
python main.py
```

---

## 📁 Files
```
student-record-system/
├── schema.sql    # DB schema + sample data
├── main.py       # Full application
└── README.md
```

---

## 🎓 SQL Concepts Demonstrated
- `CREATE TABLE` with Primary Keys, Foreign Keys, `UNIQUE`, `CHECK`, `DEFAULT`
- `INSERT`, `SELECT`, `UPDATE`, `DELETE` (full CRUD)
- `JOIN` (INNER JOIN across 3 tables)
- `GROUP BY` with `AVG()`, `COUNT()`, `MAX()`, `MIN()`
- Subqueries in `WHERE` clause
- `ON DELETE CASCADE`
- `ENUM` data type

---
*Mehak · B.Sc. Physical Sciences (CS) · Shivaji College, University of Delhi*
