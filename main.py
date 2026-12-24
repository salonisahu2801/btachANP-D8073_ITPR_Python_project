from student_manager import StudentManager

def show_menu():
    print("\n" + "=" * 48)
    print("       STUDENT PERFORMANCE RECORD SYSTEM")
    print("=" * 48)
    print("1. Add student")
    print("2. View all students")
    print("3. Search student by roll number")
    print("4. Update student marks")
    print("5. Delete student")
    print("6. Show class topper")
    print("7. Sort students by percentage")
    print("8. Exit")
    print("=" * 48)

def read_marks():
    subjects = ["Python", "SQL", "Excel", "PowerBI"]
    marks = {}
    for subject in subjects:
        while True:
            try:
                value = int(input(f"Enter {subject} marks (0-100): "))
                if 0 <= value <= 100:
                    marks[subject] = value
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid whole number.")
    return marks

def print_student(student):
    print("-" * 48)
    print(f"Roll No.   : {student['roll_no']}")
    print(f"Name       : {student['name']}")
    print(f"Branch     : {student['branch']}")
    print(f"Total      : {student['total']}/400")
    print(f"Average    : {student['average']:.2f}")
    print(f"Percentage : {student['percentage']:.2f}%")
    print(f"Result     : {student['result']}")
    print(f"Grade      : {student['grade']}")
    print("-" * 48)

def main():
    manager = StudentManager()
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            roll_no = input("Enter roll number: ").strip()
            name = input("Enter student name: ").strip()
            branch = input("Enter branch: ").strip()
            if not roll_no or not name or not branch:
                print("All details are required.")
                continue
            if manager.find_student(roll_no):
                print("A student with this roll number already exists.")
                continue
            manager.add_student(roll_no, name, branch, read_marks())
            print("Student added successfully.")

        elif choice == "2":
            students = manager.get_all_students()
            if not students:
                print("No student records found.")
            for student in students:
                print_student(student)

        elif choice == "3":
            roll_no = input("Enter roll number to search: ").strip()
            student = manager.find_student(roll_no)
            if student:
                print_student(student)
            else:
                print("Student not found.")

        elif choice == "4":
            roll_no = input("Enter roll number to update: ").strip()
            if manager.find_student(roll_no):
                manager.update_marks(roll_no, read_marks())
                print("Marks updated successfully.")
            else:
                print("Student not found.")

        elif choice == "5":
            roll_no = input("Enter roll number to delete: ").strip()
            if manager.delete_student(roll_no):
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        elif choice == "6":
            topper = manager.get_topper()
            if topper:
                print("CLASS TOPPER")
                print_student(topper)
            else:
                print("No student records found.")

        elif choice == "7":
            students = manager.get_sorted_students()
            if not students:
                print("No student records found.")
            for student in students:
                print_student(student)

        elif choice == "8":
            print("Thank you for using Student Performance Record System!")
            break
        else:
            print("Invalid choice. Please select 1 to 8.")

if __name__ == "__main__":
    main()
