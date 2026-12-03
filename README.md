# CBSE Class 12 Computer Science Project — Library Management System (Python + MySQL)

A complete, tested **CBSE Class 12 Computer Science (083) project** for the **2026–27** practical exam: a menu-driven **Library Management System** with **Python–MySQL connectivity** (`mysql.connector`). It uses only functions, no classes, which matches the Class 12 syllabus. It comes with sample data, sample output and viva questions.

Made by [CSIP12](https://csip12.in), a free site for CBSE Class 11 & 12 CS and IP students.

> **Use it to learn, not to copy.** Change the tables, add your own features and write the report in your own words. Examiners ask about your code in the viva.

---

## Features

| # | Menu option | What it shows in the syllabus |
| :-- | :--- | :--- |
| 1–5 | Add, view, search, update and delete books | `INSERT`, `SELECT`, `LIKE`, `UPDATE`, `DELETE`, `commit()` |
| 6–7 | Add and view members | Input validation, `IntegrityError` handling |
| 8–9 | Issue and return a book (₹2 fine per late day) | `datetime`, `AUTO_INCREMENT`, updating two tables |
| 10 | Books currently issued | Equi-join of three tables |
| 11 | Overdue report | `DATEDIFF`, `CURDATE()` |
| 12 | Category-wise report | `GROUP BY`, `COUNT`, `SUM` |
| 13 | Fine report | `GROUP BY … HAVING` |

## Database: `library_db`

| Table | Columns |
| :--- | :--- |
| `books` | book_id (PK), title, author, category, copies |
| `members` | member_id (PK), name, class_sec, phone |
| `issues` | issue_id (PK, auto), book_id (FK), member_id (FK), issue_date, due_date, return_date, fine |

## How to run

1. Install **Python 3** and **MySQL** (or XAMPP / MariaDB).
2. Install the connector:
   ```
   pip install mysql-connector-python
   ```
3. Optional: load the sample data:
   ```
   mysql -u root -p < library_management/setup.sql
   ```
4. Run the program:
   ```
   python library_management/main.py
   ```
   Type your MySQL host, user and password when asked. The password is never stored in the code. The program creates the database and tables on its own the first time it runs.

See [`sample_output.txt`](library_management/sample_output.txt) for a full sample run.

## Files

| File | Purpose |
| :--- | :--- |
| [`library_management/main.py`](library_management/main.py) | Python front end (menu, all functions) |
| [`library_management/setup.sql`](library_management/setup.sql) | Creates the database with sample books, members and issues |
| [`library_management/sample_output.txt`](library_management/sample_output.txt) | Output of a sample run for your report |

## What to put in the project report

1. Certificate and acknowledgement
2. Introduction and objective of the project
3. Hardware and software requirements
4. Database design (tables above)
5. Source code (`main.py`)
6. Output screenshots
7. Bibliography

## Viva questions

1. **What is the front end and the back end?** Python is the front end and MySQL is the back end.
2. **Why is `commit()` needed?** It saves `INSERT`, `UPDATE` and `DELETE` changes permanently in the database.
3. **What does `cursor()` return?** A cursor object that runs SQL queries and holds their results.
4. **`fetchone()` vs `fetchall()`?** `fetchone()` returns one row as a tuple; `fetchall()` returns all rows as a list of tuples.
5. **Why use `%s` placeholders?** The values are passed separately, which avoids SQL errors and SQL injection.
6. **Primary key vs foreign key?** A primary key uniquely identifies a row; a foreign key links to the primary key of another table.
7. **`WHERE` vs `HAVING`?** `WHERE` filters rows before grouping; `HAVING` filters groups after `GROUP BY`.
8. **What does `rowcount` tell you?** How many rows the last `UPDATE` or `DELETE` changed.

## More from CSIP12

* [Personalised Class 12 CS / IP project with report (PDF)](https://csip12.in/projects/)
* [Class 12 Computer Science notes](https://csip12.in/notes/class-12-computer-science)
* [Class 12 CS important programs](https://csip12.in/programs/class-12-computer-science)
* [Online MySQL practice lab](https://csip12.in/sql-lab) · [Online Python compiler](https://csip12.in/compiler)
* [IP project: Student Result Analysis (Pandas + Matplotlib)](https://github.com/srimanta-ghosh/cbse-class-12-ip-project-student-result-analysis)
* [More Class 12 Python, Pandas & SQL programs](https://github.com/srimanta-ghosh/cbse-class-12-cs-ip-python-sql)

## License
[MIT](LICENSE)
