import csv
import os

FILENAME = "students.csv"

# Create file if it does not exist
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Admission Number", "Course"])

def add_student():
    name = input("Enter student name: ")
    admission = input("Enter admission number: ")
    course = input("Enter course: ")

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, admission, course])

    print("Student added successfully!\n")

def view_students():
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
    print()

def search_student():
    search = input("Enter admission number to search: ")
    found = False

    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if search in row:
                print("Student found:", row)
                found = True

    if not found:
        print("Student not found.")
    print()

def delete_student():
    admission = input("Enter admission number to delete: ")
    rows = []

    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if admission not in row:
                rows.append(row)

    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Student deleted (if existed).\n")

def main():
    while True:
        print("==== Student Management System ====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()