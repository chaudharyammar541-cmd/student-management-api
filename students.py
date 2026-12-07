# Student Management API - first small working code
# This file keeps a simple list of students in memory.
# It can add a student and show the list of students.

students = []


def add_student(name, student_id):
    # Add one student to the list.
    # name is the student name, student_id is their ID number.
    student = {"id": student_id, "name": name}
    students.append(student)
    return student


def list_students():
    # Show all students in the list.
    return students


if __name__ == "__main__":
    # Example: add two students, then show the list.
    add_student("Ammar Nadeem", 1)
    add_student("Ali Khan", 2)
    print(list_students())
