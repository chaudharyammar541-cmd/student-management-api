# Student Management API - first small working code
# This file keeps a simple list of students in memory.
# It can add a student, show the list, find one student by ID,
# change one student's name by ID, and delete one student by ID.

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


def update_student(student_id, new_name):
    # Change one student's name by their ID number.
    # Look through the list, one student at a time.
    # If the ID matches, change that student's name and give back True, which means "done".
    # If no one matches, give back False, which means "not found".
    for student in students:
        if student["id"] == student_id:
            student["name"] = new_name
            return True
    return False


def delete_student(student_id):
    # Remove one student by their ID number.
    # Look through the list, one student at a time.
    # If the ID matches, remove that student and give back True, which means "done".
    # If no one matches, give back False, which means "not found".
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return True
    return False


if __name__ == "__main__":
    # Example: add two students, show the list, find one by ID,
    # change one student's name, then delete one by ID and show the list again.
    add_student("Ammar Nadeem", 1)
    add_student("Ali Khan", 2)
    print(list_students())
    print(find_student(2))
    print(update_student(2, "Ali Ahmed"))
    print(list_students())
    print(delete_student(1))
    print(list_students())
