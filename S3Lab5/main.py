# print(26%20+1) # = 7
from open_file import long_str_from_file, numbers_params
from Student import Student, AcademicGroup
from Table import Table, Gun
from faker import Faker

if __name__ == '__main__':

    longest_word, length = long_str_from_file('words.txt')
    print(f"Самое длинное слово: {longest_word}")
    print(f"Его длина: {length}")

    numbers_params: dict = numbers_params("numbers.txt")
    print(numbers_params)

    fake = Faker("ru_RU")

    group = AcademicGroup(max_students=10, min_students=1)
    for x in range(10):
        x += 1
        student = Student(f"{fake.name()}", fake.date())
        group.add_student(student)

    group.to_json()
    group2 = AcademicGroup(1, 1)
    group2.from_json()
    print(group2)

    Thompson = Gun("Thompson", 500)
    Glock800 = Gun("Glock800", 600)
    DP28 = Gun("DP28", 800)
    P1911 = Gun("P1911", 800)

    table = Table(5)
    table.put_on(Thompson)
    table.put_on(Glock800)
    table.put_on(DP28)
    table.put_on(P1911)
    print(table)

    table.remove_item("Thompson", 500)
    print(table)
    print(table.get_all_price())

    print(list(map(str, table.find_cost(800))))

    table.to_json()
    table2 = Table(5)
    table2.from_json(Gun)
    print(table2)
