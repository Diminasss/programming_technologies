# print(26 % 20 + 1)

class Student:
    def __init__(self, full_name: str, admission_date: str) -> None:
        self.full_name = full_name  # Имя
        self.admission_date = admission_date  # Дата приёма

    def __str__(self) -> str:
        return f"Студент: {self.full_name}, Дата приёма: {self.admission_date}"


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
            print(f"Студент {student.full_name} добавлен в группу.")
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

    def __str__(self) -> str:
        return f"Группа: Максимум студентов - {self.max_students}, Минимум студентов - {self.min_students}, Студентов в данный момент - {self.count_students()}"


if __name__ == "__main__":
    group: None | AcademicGroup = None
    while True:

        command: int = int(input("\033[0mКоманда 0 - Создать группу\nКоманда 1 - Добавить студента\nКоманда 2 - Удалить студента\nКоманда 3 - Найти студента\nКоманда 4 - Количество студентов в группе.\nВывести группу - 5\nВведите команду: "))

        if command == 0:
            print("-----Создание группы-----")
            maxim: int = int(input("Введите максимальное количество студентов: "))
            minim: int = int(input("Введите минимальное количество студентов: "))
            group: AcademicGroup = AcademicGroup(maxim, minim)
            print("Группа создана. Обратите внимание, что повторное создание группы приведёт к её перезаписи.")
            print(group)

        if command == 1 and group is not None:
            print("-----Добавление студента-----")
            name: str = str(input("Введите имя студента: "))
            date: str = str(input("Введите дату: "))
            try:
                group.add_student(Student(name, date))
                print("Студент успешно добавлен.")
            except GroupIsCrowdedException:
                print("Группа заполнена. Больше добавить студентов не получится.")

        if command == 2 and group is not None:
            print("-----Удалить студента-----")
            name: str = str(input("Введите имя студента: "))
            date: str = str(input("Введите дату: "))
            try:
                group.remove_student(name, date)
                print("Студент успешно удалён")
            except StudentIsNotInListException:
                print("Студента нет в списке")
            except GroupCantBeSmallerException:
                print("Минимальный размер группы уже достигнут")

        if command == 3 and group is not None:
            print("-----Найти студента-----")
            name: str = str(input("Введите имя студента: "))
            try:
                group.find_student_by_name(name)
                print("Студент успешно найден")
            except StudentIsNotInListException:
                print("Студента нет в списке")

        if command == 4 and group is not None:
            print("-----Количество студентов в группе-----")
            print(group.count_students())

        if command == 5 and group is not None:
            print("-----Список группы-----")
            group.list()

        if group is None:
            print("\033[31mСначала вам требуется создать группу")
