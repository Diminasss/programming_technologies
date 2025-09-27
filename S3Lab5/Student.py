# 15
import json


class Student:
    def __init__(self, full_name: str, admission_date: str) -> None:
        self.full_name = full_name  # Имя
        self.admission_date = admission_date  # Дата приёма

    def __str__(self) -> str:
        return f"Студент: {self.full_name}, Дата приёма: {self.admission_date}"

# ======================================================================================================================


class GroupIsCrowdedException(Exception):
    pass


class StudentIsNotInListException(Exception):
    pass


class GroupCantBeSmallerException(Exception):
    pass


class AcademicGroup:

    def __init__(self, max_students: int, min_students: int) -> None:
        self.min_students: int = min_students
        self.max_students: int = max_students
        self.students: list = []

    def count_students(self) -> int:
        return len(self.students)

    def add_student(self, student: Student) -> None:
        if self.count_students() < self.max_students:
            self.students.append(student)
            # print(f"Студент {student.full_name} добавлен в группу.")
        else:
            raise GroupIsCrowdedException

    def remove_student(self, full_name: str, admission_date: str) -> None:
        if self.count_students() > self.min_students:
            c = 0
            for x in self.students:
                if x.full_name == full_name and x.admission_date == admission_date:
                    self.students.pop(c)
                    print(f"Студент {full_name}, {admission_date} удалён из группы.")
                    break
                c += 1
            else:
                raise StudentIsNotInListException
        else:
            raise GroupCantBeSmallerException

    def find_student_by_name(self, name: str) -> None:
        found_students: list[Student] = [student for student in self.students if student.full_name == name]
        if found_students:
            print(f"Найден студент '{name}':")
            for student in found_students:
                print(student)
        else:
            raise StudentIsNotInListException

    def list(self) -> None:
        for x in self.students:
            print(x)

    def to_json(self) -> None:
        with open("academic_group.json", "w", encoding="utf-8") as f:
            dump = json.dumps(self, default=lambda o: o.__dict__, sort_keys=True, indent=4)
            f.write(dump)

    def from_json(self) -> None:
        with open("academic_group.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            self.students = [Student(str(x["full_name"]), str(x["admission_date"])) for x in data["students"]]
            self.min_students = int(data["min_students"])
            self.max_students = int(data["max_students"])

    def to_txt(self) -> None:
        with open("academic_group.txt", "w", encoding="utf-8") as f:
            dump = json.dumps(self, default=lambda o: o.__dict__, sort_keys=True, indent=4)
            f.write(dump)

    def from_txt(self) -> None:
        with open("academic_group.txt", "r", encoding="utf-8") as f:
            data = json.load(f)
            self.students = [Student(str(x["full_name"]), str(x["admission_date"])) for x in data["students"]]
            self.min_students = int(data["min_students"])
            self.max_students = int(data["max_students"])

    def __str__(self) -> str:
        line = ""
        for x in self.students:
            line += str(x)
            line += "\n"
        return f"Группа: Максимум студентов - {self.max_students}, Минимум студентов - {self.min_students}, Студентов в данный момент - {self.count_students()}\n{line}"
