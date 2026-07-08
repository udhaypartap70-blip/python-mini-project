students = {}

while True:
    print("---------- STUDENT RESULT MANAGEMENT SYSTEM ----------")
    print("1. Add Student Result")
    print("2. View Student Result")
    print("3. View All Students")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")
    print("--------------------------------------------------------")

    choice = int(input("Enter your choice (1-6): "))

    if choice == 1:
        name = input("Enter student name: ")
        sub1 = float(input("Enter marks for Subject 1: "))
        sub2 = float(input("Enter marks for Subject 2: "))
        sub3 = float(input("Enter marks for Subject 3: "))

        total = sub1 + sub2 + sub3
        percentage = total / 3

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "Fail"

        students[name] = {
            "sub1": sub1,
            "sub2": sub2,
            "sub3": sub3,
            "total": total,
            "percentage": percentage,
            "grade": grade
        }

        print("\nResult added successfully!\n")

    elif choice == 2:
        name = input("Enter student name to search: ")
        if name in students:
            data = students[name]
            print("\nName:", name)
            print("Subject 1:", data["sub1"])
            print("Subject 2:", data["sub2"])
            print("Subject 3:", data["sub3"])
            print("Total:", data["total"])
            print("Percentage:", round(data["percentage"], 2))
            print("Grade:", data["grade"], "\n")
        else:
            print("\nStudent not found!\n")

    elif choice == 3:
        if len(students) == 0:
            print("\nNo records found!\n")
        else:
            print("\nAll Student Records")
            for name in students:
                data = students[name]
                print(name, "-> Total:", data["total"], "| Percentage:", round(data["percentage"], 2), "| Grade:", data["grade"])
            print()

    elif choice == 4:
        name = input("Enter student name to update: ")
        if name in students:
            sub1 = float(input("Enter new marks for Subject 1: "))
            sub2 = float(input("Enter new marks for Subject 2: "))
            sub3 = float(input("Enter new marks for Subject 3: "))

            total = sub1 + sub2 + sub3
            percentage = total / 3

            if percentage >= 90:
                grade = "A+"
            elif percentage >= 75:
                grade = "A"
            elif percentage >= 60:
                grade = "B"
            elif percentage >= 40:
                grade = "C"
            else:
                grade = "Fail"

            students[name] = {
                "sub1": sub1,
                "sub2": sub2,
                "sub3": sub3,
                "total": total,
                "percentage": percentage,
                "grade": grade
            }

            print("\nRecord updated successfully!\n")
        else:
            print("\nStudent not found!\n")

    elif choice == 5:
        name = input("Enter student name to delete: ")
        if name in students:
            del students[name]
            print("\nRecord deleted successfully!\n")
        else:
            print("\nStudent not found!\n")

    elif choice == 6:
        print("\nExiting the system. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please select between 1-6.\n")