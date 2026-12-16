"""In-memory student store. Replaced by a database in the API version."""

students = []


def add_student(name, student_id):
    student = {"id": student_id, "name": name}
    students.append(student)
    return student


def list_students():
    return students


def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def update_student(student_id, new_name):
    student = find_student(student_id)
    if student is None:
        return False
    student["name"] = new_name
    return True


def delete_student(student_id):
    student = find_student(student_id)
    if student is None:
        return False
    students.remove(student)
    return True


if __name__ == "__main__":
    add_student("Ammar Nadeem", 1)
    add_student("Ali Khan", 2)
    print(list_students())
    print(find_student(2))
    print(update_student(2, "Ali Ahmed"))
    print(list_students())
    print(delete_student(1))
    print(list_students())
