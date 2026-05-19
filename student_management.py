import mysql.connector

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="avra123",
    database="studentdb"
)

cursor = db.cursor()

# Add Student
def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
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

# Search Student
def search_student():
    name = input("Enter Student Name: ")

    sql = "SELECT * FROM students WHERE name = %s"

    cursor.execute(sql, (name,))

    records = cursor.fetchall()

    if records:
        print("\n--- Search Result ---")
        for row in records:
            print(row)
    else:
        print("Student Not Found!")

# Update Student
def update_student():
    student_id = int(input("Enter Student ID to Update: "))

    new_name = input("Enter New Name: ")
    new_age = int(input("Enter New Age: "))
    new_dept = input("Enter New Department: ")

    sql = """
    UPDATE students
    SET name = %s, age = %s, department = %s
    WHERE id = %s
    """

    val = (new_name, new_age, new_dept, student_id)

    cursor.execute(sql, val)
    db.commit()

    print("Student Updated Successfully!")

# Delete Student
def delete_student():
    student_id = int(input("Enter Student ID to Delete: "))

    sql = "DELETE FROM students WHERE id = %s"

    cursor.execute(sql, (student_id,))
    db.commit()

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