-- ============================================================
-- Student Record Management System — Database Schema
-- Normalized to 3NF | 4 Tables | MySQL
-- Course: DBMS | Grade: O (Outstanding – 10 GP)
-- Shivaji College, University of Delhi
-- ============================================================

CREATE DATABASE IF NOT EXISTS student_record_db;
USE student_record_db;

-- ── TABLE 1: Students ──────────────────────────────────────
CREATE TABLE IF NOT EXISTS Students (
    student_id   INT          AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(100) NOT NULL,
    email        VARCHAR(120) UNIQUE NOT NULL,
    phone        VARCHAR(15),
    dob          DATE,
    gender       ENUM('Male','Female','Other'),
    address      VARCHAR(255),
    enrolled_on  DATE DEFAULT (CURDATE())
);

-- ── TABLE 2: Courses ───────────────────────────────────────
CREATE TABLE IF NOT EXISTS Courses (
    course_id    INT          AUTO_INCREMENT PRIMARY KEY,
    course_name  VARCHAR(120) NOT NULL,
    course_code  VARCHAR(20)  UNIQUE NOT NULL,
    credits      INT          NOT NULL,
    semester     INT          NOT NULL
);

-- ── TABLE 3: Marks (Student ↔ Course relationship) ────────
CREATE TABLE IF NOT EXISTS Marks (
    mark_id      INT AUTO_INCREMENT PRIMARY KEY,
    student_id   INT NOT NULL,
    course_id    INT NOT NULL,
    marks_obtained DECIMAL(5,2) NOT NULL CHECK (marks_obtained BETWEEN 0 AND 100),
    max_marks    DECIMAL(5,2) NOT NULL DEFAULT 100,
    exam_date    DATE,
    FOREIGN KEY (student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id)  REFERENCES Courses(course_id)   ON DELETE CASCADE,
    UNIQUE KEY unique_student_course (student_id, course_id)
);

-- ── TABLE 4: Attendance ────────────────────────────────────
CREATE TABLE IF NOT EXISTS Attendance (
    attendance_id   INT AUTO_INCREMENT PRIMARY KEY,
    student_id      INT  NOT NULL,
    course_id       INT  NOT NULL,
    total_classes   INT  NOT NULL DEFAULT 0,
    classes_attended INT NOT NULL DEFAULT 0,
    FOREIGN KEY (student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id)  REFERENCES Courses(course_id)   ON DELETE CASCADE,
    UNIQUE KEY unique_attendance (student_id, course_id)
);

-- ── SAMPLE DATA ────────────────────────────────────────────
INSERT INTO Students (name, email, phone, dob, gender) VALUES
('Arjun Sharma',   'arjun@email.com',   '9876543210', '2003-05-14', 'Male'),
('Priya Singh',    'priya@email.com',   '9876543211', '2003-08-22', 'Female'),
('Rahul Verma',    'rahul@email.com',   '9876543212', '2002-11-09', 'Male'),
('Sneha Gupta',    'sneha@email.com',   '9876543213', '2003-02-17', 'Female'),
('Karan Mehta',    'karan@email.com',   '9876543214', '2002-07-30', 'Male');

INSERT INTO Courses (course_name, course_code, credits, semester) VALUES
('Data Structures',             'CS201', 4, 3),
('Database Management Systems', 'CS202', 4, 3),
('Operating Systems',           'CS301', 4, 5),
('Python Programming',          'CS101', 3, 1),
('Web Development',             'CS401', 3, 5);

INSERT INTO Marks (student_id, course_id, marks_obtained, exam_date) VALUES
(1, 1, 85.5,  '2024-11-15'),
(1, 2, 91.0,  '2024-11-16'),
(2, 1, 78.0,  '2024-11-15'),
(2, 2, 88.5,  '2024-11-16'),
(3, 1, 92.0,  '2024-11-15'),
(3, 3, 76.5,  '2024-11-17'),
(4, 2, 95.0,  '2024-11-16'),
(4, 4, 89.0,  '2024-11-18'),
(5, 3, 82.5,  '2024-11-17'),
(5, 5, 90.0,  '2024-11-19');

INSERT INTO Attendance (student_id, course_id, total_classes, classes_attended) VALUES
(1, 1, 40, 36), (1, 2, 38, 35),
(2, 1, 40, 30), (2, 2, 38, 32),
(3, 1, 40, 38), (3, 3, 42, 40),
(4, 2, 38, 37), (4, 4, 35, 33),
(5, 3, 42, 38), (5, 5, 36, 34);
