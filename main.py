print("Welcome to Student Registration System")
students = {}

def register_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    students[sid] = {
        "Name": name,
        "Age": age,
        "Course": course
    }

    print("Student Registered Successfully")

def view_students():
    if not students:
        print("No students registered")
        return

    print("\nRegistered Students")
    for sid, data in students.items():
        print("ID:", sid)
        print("Name:", data["Name"])
        print("Age:", data["Age"])
        print("Course:", data["Course"])
        print("------------------")

def search_student():
    sid = input("Enter Student ID to search: ")

    if sid in students:
        data = students[sid]
        print("Name:", data["Name"])
        print("Age:", data["Age"])
        print("Course:", data["Course"])
    else:
        print("Student not found")

while True:
    print("\nStudent Registration System")
    print("1. Register Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Thank you")
        break
    else:
        print("Invalid choice")
