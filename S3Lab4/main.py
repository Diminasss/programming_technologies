from Car import Car
from Stack import Stack


def add(obj: str):
    return "\033[36m" + "-" * 10 + obj + "-" * 10 + "\033[0m"


if __name__ == '__main__':

    print(add("Создание класса Car"))
    my_car = Car('Audi', 15)
    print(my_car)
    print("")

    print(add("Добавление к классу целого числа и числа с плавающей точкой"))
    print("Класс до:", my_car)
    my_car = my_car + 12
    print("Добавлено целое:", my_car)
    my_car = my_car + 0.5
    print("Добавлено float:", my_car)
    print("")

    print(add("Добавление к классу Car строки"))
    try:
        my_car = my_car + "ыы"
    except TypeError as e:
        print(f"\033[31mПроизошла ошибка TypeError: {e}\033[0m")
    print("")

    print(add("Вычитание из класса целого числа и числа с плавающей точкой"))
    print("Класс до:", my_car)
    my_car = my_car - 12
    print("Вычтено целое:", my_car)
    my_car = my_car - 0.5
    print("Вычтено float:", my_car)
    print("")

    print(add("Вычитание из класса Car строки"))
    try:
        my_car = my_car + "ыы"
    except TypeError as e:
        print(f"\033[31mПроизошла ошибка TypeError: {e}\033[0m")
    print("")

    print(add("Получение дистанции"))
    print("Дистанция", my_car.distance(3))
    print("")

    print(add("Создание стека"))
    my_stack = Stack()
    print("Стек:", my_stack)
    print("")

    print(add("Добавление элементов в стек"))
    my_stack += 1
    my_stack += 2
    my_stack += 3
    print("Стек после добавления элементов:", my_stack)
    print("")

    print(add("Получение длины стека"))
    print("Длина стека:", len(my_stack))
    print("")

    print(add("Удаление элемента из стека"))
    my_stack -= 3
    print("Стек после удаления элемента:", my_stack)
    print("")

    print(add("Получение данных о значении последнего элемента в стеке"))
    print("Последний элемент в стеке:", my_stack.get_data())
    print("")

    print(add("Проверка, пуст ли стек"))
    print("Стек пустой?", my_stack.is_empty())
    print("")

    print(add("Получение длины стека с использованием метода len"))
    print("Длина стека:", my_stack.len())
    print("")

    print(add("Удаление всех элементов из стека"))
    while not my_stack.is_empty():
        my_stack.pop()
    print("Стек после удаления всех элементов:", my_stack)
