import statistics

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "1234"

students = {
    "Siddu": [92, 76, 88],
    "jk": [89, 92, 93],
    "Anish": [83, 90, 99],
    "Shaahid": [81, 95, 43]
}


def login():
    print("\n===== Admin Login =====")

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print("\nLogin successful!")
        return True
    else:
        print("\nInvalid username or password!")
        return False


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"


def enter_grades():

    name = input("\nEnter student name: ")

    try:
        grade = float(input("Enter grade: "))

        if name in students:
            students[name].append(grade)
        else:
            students[name] = [grade]

        print("\nGrade added successfully!")

    except ValueError:
        print("Please enter a valid number.")


def remove_student():

    name = input("\nEnter student name to remove: ")

    if name in students:
        del students[name]
        print("Student removed successfully!")

    else:
        print("Student not found.")


def average_grades():

    print("\n===== Student Average Grades =====")

    if len(students) == 0:
        print("No students available.")
        return

    for name, grades in students.items():

        average = statistics.mean(grades)
        grade = calculate_grade(average)

        print("\nStudent:", name)
        print("Grades:", grades)
        print("Average:", round(average, 2))
        print("Grade:", grade)


def display_students():

    print("\n===== Student List =====")

    if not students:
        print("No students available.")
        return

    for name, grades in students.items():
        print(name, ":", grades)


def menu():

    while True:

        print("\n==============================")
        print("   STUDENT GRADING SYSTEM")
        print("==============================")

        print("1. Enter Grades")
        print("2. Remove Student")
        print("3. Calculate Average Grades")
        print("4. Display Students")
        print("5. Exit")

        try:
            choice = int(input("\nChoose an option: "))

            if choice == 1:
                enter_grades()

            elif choice == 2:
                remove_student()

            elif choice == 3:
                average_grades()

            elif choice == 4:
                display_students()

            elif choice == 5:
                print("\nExiting system...")
                break

            else:
                print("Invalid option!")

        except ValueError:
            print("Please enter a number.")


if login():
    menu()