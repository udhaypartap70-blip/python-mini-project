import csv

input_file = "students.csv"
output_file = "results.csv"


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "Fail"


def process_students():
    try:
        infile = open(input_file, "r")
        reader = csv.reader(infile)
        rows = list(reader)
        infile.close()
    except FileNotFoundError:
        print("\nError: Input file '" + input_file + "' not found!\n")
        return

    header = rows[0]
    data_rows = rows[1:]

    results = []
    results.append(["Name", "Subject1", "Subject2", "Subject3", "Total", "Percentage", "Grade"])

    for row in data_rows:
        name = row[0]
        sub1 = float(row[1])
        sub2 = float(row[2])
        sub3 = float(row[3])

        total = sub1 + sub2 + sub3
        percentage = total / 3
        grade = calculate_grade(percentage)

        results.append([name, sub1, sub2, sub3, total, round(percentage, 2), grade])

    outfile = open(output_file, "w", newline="")
    writer = csv.writer(outfile)
    writer.writerows(results)
    outfile.close()

    print("\nResults processed and saved to '" + output_file + "' successfully!\n")


def view_results():
    try:
        file = open(output_file, "r")
        reader = csv.reader(file)
        rows = list(reader)
        file.close()

        print("\n---------- STUDENT RESULTS ----------")
        for row in rows:
            print(row)
        print("--------------------------------------\n")

    except FileNotFoundError:
        print("\nNo results found! Please process students first.\n")


def create_sample_file():
    file = open(input_file, "w", newline="")
    writer = csv.writer(file)
    writer.writerow(["Name", "Subject1", "Subject2", "Subject3"])
    writer.writerow(["Amit", 85, 90, 78])
    writer.writerow(["Riya", 60, 55, 70])
    writer.writerow(["Sahil", 40, 35, 30])
    writer.writerow(["Neha", 95, 92, 98])
    file.close()
    print("\nSample input file '" + input_file + "' created successfully!\n")


while True:
    print("---------- STUDENT GRADE FILE MANAGER ----------")
    print("1. Create Sample Input File")
    print("2. Process Students and Compute Grades")
    print("3. View Results")
    print("4. Exit")
    print("---------------------------------------------------")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        create_sample_file()
    elif choice == "2":
        process_students()
    elif choice == "3":
        view_results()
    elif choice == "4":
        print("\nExiting the program. Goodbye!")
        break
    else:
        print("\nInvalid choice! Please select between 1-4.\n")