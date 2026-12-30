"""Student Grade Calculator.

Calculates a course's final mark, letter grade and grade point from
tests, assignments, projects and the final exam.
"""

import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("results.csv")


def save_result(name, programme, course, mark, grade, point):
    """Add one result to results.csv, with a header row if the file is new."""
    new_file = not CSV_FILE.exists()
    with CSV_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["Name", "Programme", "Course", "Final Mark", "Grade", "Grade Point"])
        writer.writerow([name, programme, course, mark, grade, point])


# Weight of each component as a percentage (total = 100)
WEIGHTS = {
    "Tests": 30,
    "Assignments": 20,
    "Projects": 10,
    "Exam": 40,
}

# (minimum mark, letter grade, grade point), highest first.
# Check this table against your university's official grading scheme.
GRADE_TABLE = [
    (80, "A", 4.00),
    (75, "A-", 3.67),
    (70, "B+", 3.33),
    (65, "B", 3.00),
    (60, "B-", 2.67),
    (55, "C+", 2.33),
    (50, "C", 2.00),
    (47, "C-", 1.67),
    (44, "D+", 1.33),
    (40, "D", 1.00),
    (0, "F", 0.00),
]


def get_text(prompt):
    """Ask until the user types something that is not blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  This field cannot be empty.")


def get_mark(component):
    """Ask until the user enters a mark from 0 to 100."""
    while True:
        try:
            mark = float(input(f"  {component} mark (0-100): "))
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 <= mark <= 100:
            return mark
        print("  The mark must be between 0 and 100.")


def calculate_final_mark(marks):
    """Return the weighted final mark out of 100."""
    total = sum(marks[name] * weight for name, weight in WEIGHTS.items())
    return round(total / 100, 2)


def get_grade(final_mark):
    """Return the letter grade and grade point for a final mark."""
    for minimum, letter, point in GRADE_TABLE:
        if final_mark >= minimum:
            return letter, point


def print_report(name, student_id, programme, course, marks):
    """Print the result slip."""
    final_mark = calculate_final_mark(marks)
    letter, point = get_grade(final_mark)
    save_result(name, programme, course, final_mark, letter, point)

    print("\n" + "=" * 46)
    print("STUDENT RESULT SLIP".center(46))
    print("=" * 46)
    print(f"Name   : {name}")
    print(f"ID     : {student_id}")
    print(f"Prog.  : {programme}")
    print(f"Course : {course}")
    print("-" * 46)
    print(f"{'Component':<14}{'Mark':>8}{'Weight':>10}{'Score':>10}")
    for component, weight in WEIGHTS.items():
        score = marks[component] * weight / 100
        print(f"{component:<14}{marks[component]:>8.2f}{weight:>9}%{score:>10.2f}")
    print("-" * 46)
    print(f"Final mark  : {final_mark:.2f}")
    print(f"Grade       : {letter}")
    print(f"Grade point : {point:.2f} / 4.00")
    print(f"Status      : {'PASS' if point > 0 else 'FAIL'}")
    print("=" * 46)


def show_grade_table():
    """Print the grading scale."""
    print(f"\n{'Min mark':<10}{'Grade':<8}{'Point'}")
    for minimum, letter, point in GRADE_TABLE:
        print(f"{minimum:<10}{letter:<8}{point:.2f}")


def calculate_student():
    """Collect one student's details and show the result."""
    print("\nEnter student details")
    name = get_text("  Name: ")
    student_id = get_text("  Student ID: ")
    programme = get_text("  Programme: ")
    course = get_text("  Course: ")
    marks = {component: get_mark(component) for component in WEIGHTS}
    print_report(name, student_id, programme, course, marks)


def main():
    """Run the menu until the user chooses to exit."""
    while True:
        print("\n=== STUDENT GRADE CALCULATOR ===")
        print("1. Calculate a student's grade")
        print("2. View grading scale")
        print("3. Exit")
        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            calculate_student()
        elif choice == "2":
            show_grade_table()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()