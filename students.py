# Student Management API - first small working code
# This file keeps a simple list of students in memory.
# It can add a student, show the list, and find one student by ID.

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


def find_student(student_id):
    # Find one student by their ID number.
    # Look through the list, one student at a time.
    # If the ID matches, give back that student.
    # If no one matches, give back None, which means "not found".
    for student in students:
        if student["id"] == student_id:
            return student
    return None


if __name__ == "__main__":
    # Example: add two students, show the list, then find one by ID.
    add_student("Ammar Nadeem", 1)
    add_student("Ali Khan", 2)
    print(list_students())
    print(find_student(2))
