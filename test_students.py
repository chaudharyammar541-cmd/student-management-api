import unittest

import students


class TestStudents(unittest.TestCase):
    def setUp(self):
        students.students.clear()

    def test_add_and_list(self):
        students.add_student("Ammar Nadeem", 1)
        self.assertEqual(len(students.list_students()), 1)
        self.assertEqual(students.list_students()[0]["name"], "Ammar Nadeem")

    def test_find(self):
        students.add_student("Ammar Nadeem", 1)
        self.assertEqual(students.find_student(1)["name"], "Ammar Nadeem")
        self.assertIsNone(students.find_student(99))

    def test_update(self):
        students.add_student("Ali Khan", 2)
        self.assertTrue(students.update_student(2, "Ali Ahmed"))
        self.assertFalse(students.update_student(99, "Nobody"))
        self.assertEqual(students.find_student(2)["name"], "Ali Ahmed")

    def test_delete(self):
        students.add_student("Ammar Nadeem", 1)
        self.assertTrue(students.delete_student(1))
        self.assertFalse(students.delete_student(1))
        self.assertEqual(students.list_students(), [])


if __name__ == "__main__":
    unittest.main()
