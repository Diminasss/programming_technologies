import unittest
from Student import Student, AcademicGroup, GroupIsCrowdedException, StudentIsNotInListException, GroupCantBeSmallerException


class TestAcademicGroup(unittest.TestCase):
    def setUp(self):
        self.group = AcademicGroup(max_students=10, min_students=5)
        self.student1 = Student(full_name="Иван Иванов", admission_date="2020-09-01")
        self.student2 = Student(full_name="Петр Петров", admission_date="2020-09-02")
        self.student3 = Student(full_name="Александр Александров", admission_date="2020-09-03")
        self.student4 = Student(full_name="Сергей Сергеев", admission_date="2020-09-04")
        self.student5 = Student(full_name="Мария Марина", admission_date="2020-09-05")
        self.student6 = Student(full_name="Анна Антонова", admission_date="2020-09-06")

    def test_add_student(self):
        self.group.add_student(self.student1)
        self.assertEqual(self.group.count_students(), 1)
        self.group.add_student(self.student2)
        self.assertEqual(self.group.count_students(), 2)
        self.group.add_student(self.student3)
        self.assertEqual(self.group.count_students(), 3)
        self.group.add_student(self.student4)
        self.assertEqual(self.group.count_students(), 4)
        self.group.add_student(self.student5)
        self.assertEqual(self.group.count_students(), 5)
        self.group.add_student(self.student6)
        self.assertEqual(self.group.count_students(), 6)

    def test_find_student_by_name(self):
        self.group.add_student(self.student1)
        self.group.add_student(self.student2)
        self.group.add_student(self.student3)
        self.group.find_student_by_name("Иван Иванов")
        self.group.find_student_by_name("Петр Петров")
        self.group.find_student_by_name("Александр Александров")
        with self.assertRaises(StudentIsNotInListException):
            self.group.find_student_by_name("Новый студент")

    def test_list(self):
        self.group.add_student(self.student1)
        self.group.add_student(self.student2)
        self.group.add_student(self.student3)
        self.group.list()

    def test_to_json(self):
        self.group.add_student(self.student1)
        self.group.add_student(self.student2)
        self.group.add_student(self.student3)
        self.group.to_json()

    def test_from_json(self):
        self.group.add_student(self.student1)
        self.group.add_student(self.student2)
        self.group.add_student(self.student3)
        self.group.to_json()
        new_group = AcademicGroup(max_students=10, min_students=5)
        new_group.from_json()
        self.assertEqual(new_group.count_students(), 3)

    def test_to_txt(self):
        self.group.add_student(self.student1)
        self.group.add_student(self.student2)
        self.group.add_student(self.student3)
        self.group.to_txt()

    def test_from_txt(self):
        self.group.add_student(self.student1)
        self.group.add_student(self.student2)
        self.group.add_student(self.student3)
        self.group.to_txt()
        new_group = AcademicGroup(max_students=10, min_students=5)
        new_group.from_txt()
        self.assertEqual(new_group.count_students(), 3)


if __name__ == '__main__':
    unittest.main()
