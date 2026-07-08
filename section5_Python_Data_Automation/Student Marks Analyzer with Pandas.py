import pandas as pd
import os

input_file = "marks.csv"
output_file = "cleaned_results.csv"


def create_sample_file():
    data = {
        "Name": ["Amit", "Riya", "Sahil", "Neha", "Karan", "Priya"],
        "Marks": [85, 55, 32, 95, 40, 20]
    }
    df = pd.DataFrame(data)
    df.to_csv(input_file, index=False)
    print("\nSample input file '" + input_file + "' created successfully!\n")


def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"


def analyze_marks():
    if not os.path.exists(input_file):
        print("\nError: Input file '" + input_file + "' not found!\n")
        return

    df = pd.read_csv(input_file)

    df["Grade"] = df["Marks"].apply(get_grade)
    df["Result"] = df["Marks"].apply(lambda m: "Pass" if m >= 40 else "Fail")

    df_sorted = df.sort_values(by="Marks", ascending=False)

    print("\n---------- ALL STUDENTS (Sorted by Marks) ----------")
    print(df_sorted.to_string(index=False))

    pass_df = df_sorted[df_sorted["Result"] == "Pass"]
    fail_df = df_sorted[df_sorted["Result"] == "Fail"]

    print("\n---------- PASSED STUDENTS ----------")
    print(pass_df.to_string(index=False))

    print("\n---------- FAILED STUDENTS ----------")
    print(fail_df.to_string(index=False))

    df_sorted.to_csv(output_file, index=False)
    print("\nCleaned results exported to '" + output_file + "' successfully!\n")


while True:
    print("---------- STUDENT MARKS ANALYZER (Pandas) ----------")
    print("1. Create Sample Input File")
    print("2. Analyze Marks and Export Results")
    print("3. Exit")
    print("---------------------------------------------------------")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        create_sample_file()
    elif choice == "2":
        analyze_marks()
    elif choice == "3":
        print("\nExiting the program. Goodbye!")
        break
    else:
        print("\nInvalid choice! Please select between 1-3.\n")