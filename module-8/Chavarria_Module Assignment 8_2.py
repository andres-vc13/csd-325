#Module Assignment 8.2
#"JSON Practice"
#Andres Chavarria
#11/26/29

#import JSON file and data
import json
from pathlib import Path

#define JSON file and load the data
def main():
    student_file = Path(__file__).with_name("Student.json")
    with student_file.open("r", encoding="utf-8") as file:
        students = json.load(file)
    
    print_students(students)
    print("-----------------Original Student list.----------------")

    # Add new data
    students.append({
        "F_Name": "Andy",
        "L_Name": "Chav",
        "Student_ID": 87241,
        "Email": "andy.chav@example.com",
    })

    print("\n------------------Updated Student list.----------------")
    print_students(students)

    # Save the updated list to the same JSON file.
    with student_file.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)
        file.write("\n")

    print("\nThe Student.json file was updated.")


def print_students(students):
    """Print one line for each student."""
    for student in students:
        print(
            f"{student['L_Name']}, {student['F_Name']} : "
            f"ID = {student['Student_ID']} , Email = {student['Email']}"
        )


if __name__ == "__main__":
    main()
