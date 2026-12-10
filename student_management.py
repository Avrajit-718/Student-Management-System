import os
import mysql.connector

# Database Connection
# Password comes from an environment variable so it is not stored in the code.
# Set it first:  Windows -> set DB_PASSWORD=yourpassword
#                Mac/Linux -> export DB_PASSWORD=yourpassword
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="studentdb"
)

cursor = db.cursor()

# Create table automatically if it does not exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        age INT,
        department VARCHAR(100)
    )
""")
db.commit()


# Add Student
def add_student():
    name = input("Enter Name: ")

    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Age must be a number!")
        return

    dept = input("Enter Department: ")

    sql = "INSERT INTO students (name, age, department) VALUES (%s, %s, %s)"
    val = (name, age, dept)

    cursor.execute(sql, val)
    db.commit()

    print("Student Added Successfully!")


# View Students
def view_students():
    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    if records:
        print("\n--- Student Records ---")
        for row in records:
            print(row)
    else:
        print("No Records Found!")


# Search Student (partial names work, e.g. "Rah" finds "Rahul")
def search_student():
    name = input("Enter Student Name: ")

    sql = "SELECT * FROM students WHERE name LIKE %s"

    cursor.execute(sql, ("%" + name + "%",))

    records = cursor.fetchall()

    if records:
        print("\n--- Search Result ---")
        for row in records:
            print(row)
    else:
        print("Student Not Found!")


# Update Student
def update_student():
    try:
        student_id = int(input("Enter Student ID to Update: "))
    except ValueError:
        print("ID must be a number!")
        return

    new_name = input("Enter New Name: ")

    try:
        new_age = int(input("Enter New Age: "))
    except ValueError:
        print("Age must be a number!")
        return

    new_dept = input("Enter New Department: ")

    sql = """
    UPDATE students
    SET name = %s, age = %s, department = %s
    WHERE id = %s
    """

    val = (new_name, new_age, new_dept, student_id)

    cursor.execute(sql, val)
    db.commit()

    # rowcount tells us how many rows were changed
    if cursor.rowcount == 0:
        print("No student found with that ID!")
    else:
        print("Student Updated Successfully!")


# Delete Student
def delete_student():
    try:
        student_id = int(input("Enter Student ID to Delete: "))
    except ValueError:
        print("ID must be a number!")
        return

    sql = "DELETE FROM students WHERE id = %s"

    cursor.execute(sql, (student_id,))
    db.commit()

    if cursor.rowcount == 0:
        print("No student found with that ID!")
    else:
        print("Student Deleted Successfully!")


# Main Menu
while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")

# Close the connection when the program ends
cursor.close()
db.close()
