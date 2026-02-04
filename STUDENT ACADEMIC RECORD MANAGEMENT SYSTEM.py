students = {
    "ID": {
        "name": "",
        "class": "",
        "subjects": {}
    }
}
# =========================
# GLOBAL STUDENT STORAGE
# =========================
students = {}

# =========================
# GRADE CALCULATION
# =========================
def calculate_grade(average):
    if average >= 75:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"

# =========================
# ADD STUDENT
# =========================
def add_student():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Student ID already exists.")
        return

    name = input("Enter Full Name: ")
    class_name = input("Enter Class: ")
    subjects = {}

    for i in range(3):
        subject = input(f"Enter subject {i+1} name: ")
        while True:
            try:
                mark = int(input(f"Enter marks for {subject} (0-100): "))
                if 0 <= mark <= 100:
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter a valid number.")
        subjects[subject] = mark

    students[student_id] = {
        "name": name,
        "class": class_name,
        "subjects": subjects
    }
    print("Student added successfully.")

# =========================
# VIEW ALL STUDENTS
# =========================
def view_all_students():
    if not students:
        print("No student records available.")
        return
    for sid, details in students.items():
        print(f"ID: {sid} | Name: {details['name']}")

# =========================
# VIEW STUDENT REPORT
# =========================
def view_student_report():
    student_id = input("Enter Student ID: ")
    if student_id not in students:
        print("Student not found.")
        return

    student = students[student_id]
    subjects = student["subjects"]
    total = sum(subjects.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    print("Name:", student["name"])
    print("Class:", student["class"])
    for subject, mark in subjects.items():
        print(subject, ":", mark)
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)

# =========================
# UPDATE MARKS
# =========================
def update_marks():
    student_id = input("Enter Student ID: ")
    if student_id not in students:
        print("Student not found.")
        return

    subject = input("Enter subject to update: ")
    if subject not in students[student_id]["subjects"]:
        print("Subject not found.")
        return

    while True:
        try:
            new_mark = int(input("Enter new mark (0-100): "))
            if 0 <= new_mark <= 100:
                break
            print("Invalid range.")
        except ValueError:
            print("Enter a valid number.")

    students[student_id]["subjects"][subject] = new_mark
    print("Marks updated.")

# =========================
# DELETE STUDENT
# =========================
def delete_student():
    student_id = input("Enter Student ID to delete: ")
    if student_id in students:
        del students[student_id]
        print("Student deleted.")
    else:
        print("Student not found.")

# =========================
# MAIN MENU
# =========================
def main_menu():
    while True:
        print("""
1. Add Student
2. View All Students
3. View Student Report
4. Update Marks
5. Delete Student
6. Exit
""")
        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            view_student_report()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            break
        else:
            print("Invalid choice.")

main_menu()
