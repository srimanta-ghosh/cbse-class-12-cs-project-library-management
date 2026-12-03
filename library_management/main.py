"""
Library Management System
CBSE Class 12 Computer Science (083) Project — Python + MySQL connectivity

Front end : Python 3 (menu-driven, functions only — as in the Class 12 syllabus)
Back end  : MySQL (database: library_db)
Module    : mysql.connector   (install with:  pip install mysql-connector-python)

More free Class 12 notes, programs and an online MySQL lab: https://csip12.in
"""

import os
import datetime
import getpass
import mysql.connector

DB_NAME = "library_db"
LOAN_DAYS = 14          # a book may be kept for 14 days
FINE_PER_DAY = 2        # Rs 2 for every late day

con = None
cur = None


# ---------------------------------------------------------------- connection
def connect():
    """Connect to MySQL, create the database and tables if they do not exist."""
    global con, cur
    host = input("MySQL host [localhost]: ").strip() or "localhost"
    user = input("MySQL user [root]: ").strip() or "root"
    # The password is never stored in the code: it is read from the
    # MYSQL_PASSWORD environment variable or typed in at run time.
    pwd = os.environ.get("MYSQL_PASSWORD")
    if pwd is None:
        pwd = getpass.getpass("MySQL password: ")
    con = mysql.connector.connect(host=host, user=user, password=pwd)
    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS " + DB_NAME)
    cur.execute("USE " + DB_NAME)
    cur.execute("""CREATE TABLE IF NOT EXISTS books(
                       book_id  INT PRIMARY KEY,
                       title    VARCHAR(60) NOT NULL,
                       author   VARCHAR(40),
                       category VARCHAR(20),
                       copies   INT DEFAULT 1)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS members(
                       member_id INT PRIMARY KEY,
                       name      VARCHAR(40) NOT NULL,
                       class_sec VARCHAR(10),
                       phone     CHAR(10))""")
    cur.execute("""CREATE TABLE IF NOT EXISTS issues(
                       issue_id    INT PRIMARY KEY AUTO_INCREMENT,
                       book_id     INT,
                       member_id   INT,
                       issue_date  DATE,
                       due_date    DATE,
                       return_date DATE,
                       fine        INT DEFAULT 0,
                       FOREIGN KEY (book_id)   REFERENCES books(book_id),
                       FOREIGN KEY (member_id) REFERENCES members(member_id))""")
    con.commit()
    print("Connected to database", DB_NAME)


# ---------------------------------------------------------------- helpers
def read_int(msg):
    """Keep asking until the user types a whole number."""
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Please enter a number.")


def show(rows, headings):
    """Print rows as a simple table."""
    if not rows:
        print("No records found.")
        return
    print(" | ".join(headings))
    print("-" * 60)
    for r in rows:
        print(" | ".join(str(x) for x in r))


# ---------------------------------------------------------------- books
def add_book():
    bid = read_int("Book ID: ")
    title = input("Title: ")
    author = input("Author: ")
    category = input("Category: ")
    copies = read_int("Number of copies: ")
    try:
        cur.execute("INSERT INTO books VALUES (%s, %s, %s, %s, %s)",
                    (bid, title, author, category, copies))
        con.commit()
        print("Book added.")
    except mysql.connector.IntegrityError:
        print("A book with this ID already exists.")


def view_books():
    cur.execute("SELECT * FROM books ORDER BY book_id")
    show(cur.fetchall(), ["ID", "Title", "Author", "Category", "Copies"])


def search_book():
    word = input("Enter part of the title or author: ")
    cur.execute("SELECT * FROM books WHERE title LIKE %s OR author LIKE %s",
                ("%" + word + "%", "%" + word + "%"))
    show(cur.fetchall(), ["ID", "Title", "Author", "Category", "Copies"])


def update_copies():
    bid = read_int("Book ID: ")
    copies = read_int("New number of copies: ")
    cur.execute("UPDATE books SET copies = %s WHERE book_id = %s", (copies, bid))
    con.commit()
    print("Updated." if cur.rowcount else "Book not found.")


def delete_book():
    bid = read_int("Book ID to delete: ")
    cur.execute("SELECT COUNT(*) FROM issues WHERE book_id = %s", (bid,))
    if cur.fetchone()[0] > 0:
        print("This book has issue records, so it cannot be deleted.")
        return
    cur.execute("DELETE FROM books WHERE book_id = %s", (bid,))
    con.commit()
    print("Deleted." if cur.rowcount else "Book not found.")


# ---------------------------------------------------------------- members
def add_member():
    mid = read_int("Member ID: ")
    name = input("Name: ")
    class_sec = input("Class & section (e.g. 12-A): ")
    phone = input("Phone (10 digits): ")
    if not (phone.isdigit() and len(phone) == 10):
        print("Invalid phone number.")
        return
    try:
        cur.execute("INSERT INTO members VALUES (%s, %s, %s, %s)",
                    (mid, name, class_sec, phone))
        con.commit()
        print("Member added.")
    except mysql.connector.IntegrityError:
        print("A member with this ID already exists.")


def view_members():
    cur.execute("SELECT * FROM members ORDER BY member_id")
    show(cur.fetchall(), ["ID", "Name", "Class", "Phone"])


# ---------------------------------------------------------------- issue / return
def issue_book():
    bid = read_int("Book ID: ")
    mid = read_int("Member ID: ")
    cur.execute("SELECT title, copies FROM books WHERE book_id = %s", (bid,))
    book = cur.fetchone()
    if book is None:
        print("Book not found.")
        return
    if book[1] < 1:
        print("No copy of", book[0], "is available.")
        return
    cur.execute("SELECT name FROM members WHERE member_id = %s", (mid,))
    member = cur.fetchone()
    if member is None:
        print("Member not found.")
        return
    today = datetime.date.today()
    due = today + datetime.timedelta(days=LOAN_DAYS)
    cur.execute("INSERT INTO issues (book_id, member_id, issue_date, due_date) "
                "VALUES (%s, %s, %s, %s)", (bid, mid, today, due))
    cur.execute("UPDATE books SET copies = copies - 1 WHERE book_id = %s", (bid,))
    con.commit()
    print(book[0], "issued to", member[0], "- return by", due)


def return_book():
    iid = read_int("Issue ID: ")
    cur.execute("SELECT book_id, due_date FROM issues "
                "WHERE issue_id = %s AND return_date IS NULL", (iid,))
    row = cur.fetchone()
    if row is None:
        print("No open issue with this ID.")
        return
    today = datetime.date.today()
    late_days = (today - row[1]).days
    fine = late_days * FINE_PER_DAY if late_days > 0 else 0
    cur.execute("UPDATE issues SET return_date = %s, fine = %s WHERE issue_id = %s",
                (today, fine, iid))
    cur.execute("UPDATE books SET copies = copies + 1 WHERE book_id = %s", (row[0],))
    con.commit()
    print("Book returned. Fine: Rs", fine)


def issued_books():
    # Equi-join of three tables
    cur.execute("""SELECT i.issue_id, b.title, m.name, i.issue_date, i.due_date
                   FROM issues i, books b, members m
                   WHERE i.book_id = b.book_id AND i.member_id = m.member_id
                     AND i.return_date IS NULL
                   ORDER BY i.due_date""")
    show(cur.fetchall(), ["Issue", "Title", "Member", "Issued", "Due"])


# ---------------------------------------------------------------- reports
def overdue_report():
    cur.execute("""SELECT i.issue_id, b.title, m.name, i.due_date,
                          DATEDIFF(CURDATE(), i.due_date) AS late_days
                   FROM issues i, books b, members m
                   WHERE i.book_id = b.book_id AND i.member_id = m.member_id
                     AND i.return_date IS NULL AND i.due_date < CURDATE()""")
    show(cur.fetchall(), ["Issue", "Title", "Member", "Due", "Days late"])


def category_report():
    # GROUP BY with aggregate functions
    cur.execute("""SELECT category, COUNT(*), SUM(copies)
                   FROM books GROUP BY category ORDER BY category""")
    show(cur.fetchall(), ["Category", "Titles", "Copies on shelf"])


def fine_report():
    cur.execute("""SELECT m.name, SUM(i.fine)
                   FROM issues i, members m
                   WHERE i.member_id = m.member_id
                   GROUP BY m.name HAVING SUM(i.fine) > 0""")
    show(cur.fetchall(), ["Member", "Total fine (Rs)"])


# ---------------------------------------------------------------- menu
def menu():
    options = {
        "1": ("Add book", add_book),
        "2": ("View all books", view_books),
        "3": ("Search book", search_book),
        "4": ("Update copies", update_copies),
        "5": ("Delete book", delete_book),
        "6": ("Add member", add_member),
        "7": ("View members", view_members),
        "8": ("Issue book", issue_book),
        "9": ("Return book", return_book),
        "10": ("Books currently issued", issued_books),
        "11": ("Overdue report", overdue_report),
        "12": ("Category-wise report", category_report),
        "13": ("Fine report", fine_report),
    }
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        for key in options:
            print(key.rjust(2), ".", options[key][0])
        print(" 0 . Exit")
        ch = input("Enter your choice: ").strip()
        if ch == "0":
            print("Thank you!")
            break
        if ch in options:
            options[ch][1]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    connect()
    try:
        menu()
    finally:
        con.close()
