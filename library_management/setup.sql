-- Library Management System - CBSE Class 12 CS project
-- Optional: run this once to create the database with sample data.
-- (main.py also creates the empty tables on its own.)
-- More SQL practice: https://csip12.in/sql-lab

CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

CREATE TABLE IF NOT EXISTS books(
    book_id  INT PRIMARY KEY,
    title    VARCHAR(60) NOT NULL,
    author   VARCHAR(40),
    category VARCHAR(20),
    copies   INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS members(
    member_id INT PRIMARY KEY,
    name      VARCHAR(40) NOT NULL,
    class_sec VARCHAR(10),
    phone     CHAR(10)
);

CREATE TABLE IF NOT EXISTS issues(
    issue_id    INT PRIMARY KEY AUTO_INCREMENT,
    book_id     INT,
    member_id   INT,
    issue_date  DATE,
    due_date    DATE,
    return_date DATE,
    fine        INT DEFAULT 0,
    FOREIGN KEY (book_id)   REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);

INSERT INTO books VALUES
(101, 'Wings of Fire',             'A P J Abdul Kalam', 'Biography', 3),
(102, 'The Story of My Experiments','M K Gandhi',       'Biography', 2),
(103, 'Godan',                     'Premchand',         'Fiction',   2),
(104, 'Malgudi Days',              'R K Narayan',       'Fiction',   4),
(105, 'Python Basics',             'CSIP12',            'Computer',  5);

INSERT INTO members VALUES
(1, 'Aarav Sharma', '12-A', '9800000001'),
(2, 'Diya Sen',     '12-B', '9800000002'),
(3, 'Kabir Das',    '11-A', '9800000003');

-- One book returned late, one still out and overdue
INSERT INTO issues (book_id, member_id, issue_date, due_date, return_date, fine) VALUES
(103, 1, '2026-10-01', '2026-10-15', '2026-10-20', 10),
(101, 2, '2026-11-01', '2026-11-15', NULL, 0);
UPDATE books SET copies = copies - 1 WHERE book_id = 101;
