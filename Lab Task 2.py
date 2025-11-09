
# Name: Kajal
# Date: November 2025
# Experiment Title: Student Marks Analyzer 
# Course: Foundations of Programming using Python (ETCCPP103)


import csv

print("==============================================")
print("     WELCOME TO STUDENT MARKS ANALYZER     ")
print("==============================================")

while True:
    print("\nMenu:")
    print("1. Enter student marks manually")
    print("2. Read marks from a CSV file")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")

    students = {}

    # Option 1: Manual entry
    if choice == '1':
        n = int(input("Enter number of students: "))
        for i in range(n):
            name = input(f"Enter name of student {i+1}: ")
            marks = float(input(f"Enter marks of {name}: "))
            students[name] = marks

    # Option 2: Read from CSV file
    elif choice == '2':
        filename = input("Enter CSV filename (e.g., marks.csv): ")
        try:
            with open(filename, newline='') as f:
                reader = csv.reader(f)
                next(reader)  # skip header
                for row in reader:
                    students[row[0]] = float(row[1])
        except FileNotFoundError:
            print("File not found. Try again.")
            continue

    elif choice == '3':
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")
        continue

    # ---------- ANALYSIS ----------
    marks = list(students.values())
    top_score = max(marks)
    avg_score = sum(marks) / len(marks)
    pass_count = sum(1 for m in marks if m >= 40)
    fail_count = len(marks) - pass_count

    print("\n----- STATISTICS -----")
    print(f"Top Score: {top_score}")
    print(f"Average Score: {avg_score:.2f}")
    print(f"Pass Count: {pass_count}")
    print(f"Fail Count: {fail_count}")

    # ---------- GRADE ASSIGNMENT ----------
    print("\n-------------------- STUDENT RESULTS --------------------")
    print(f"{'Name':<15}{'Marks':<10}{'Grade':<10}")
    print("----------------------------------------------------------")

    grades = {}
    for name, marks in students.items():
        if marks >= 90:
            grade = "A"
        elif marks >= 80:
            grade = "B"
        elif marks >= 70:
            grade = "C"
        elif marks >= 60:
            grade = "D"
        else:
            grade = "F"
        grades[name] = grade
        print(f"{name:<15}{marks:<10}{grade:<10}")


    # ---------- EXPORT TO CSV ----------
    export = input("\nDo you want to export results to CSV? (y/n): ").lower()
    if export == 'y':
        with open("results.csv", "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Marks", "Grade"])
            for name, marks in students.items():
                writer.writerow([name, marks, grades[name]])
        print("Results saved to results.csv")

    again = input("\nDo you want to analyze again? (y/n): ").lower()
    if again != 'y':
        print("Goodbye!")
        break
