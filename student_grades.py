# Task 2: Manage student grades using a dictionary.
student_grades = {}

while True:
    print("\nStudent Grades")
    print("1. Add a student")
    print("2. Update a student's grade")
    print("3. Display all grades")
    print("4. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        name = input("Enter student name: ").strip()
        if not name:
            print("Student name cannot be empty.")
        elif name in student_grades:
            print("Student already exists. Use option 2 to update the grade.")
        else:
            grade = input("Enter grade: ").strip()
            if grade:
                student_grades[name] = grade
                print("Student added successfully.")
            else:
                print("Grade cannot be empty.")

    elif choice == "2":
        name = input("Enter student name: ").strip()
        if name in student_grades:
            grade = input("Enter new grade: ").strip()
            if grade:
                student_grades[name] = grade
                print("Grade updated successfully.")
            else:
                print("Grade cannot be empty.")
        else:
            print("Student not found.")

    elif choice == "3":
        if student_grades:
            for name, grade in student_grades.items():
                print(name + ": " + grade)
        else:
            print("No student grades available.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")
