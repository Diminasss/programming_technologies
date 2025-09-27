from typing import Generic, TypeVar, Optional
from dataclasses import dataclass

T = TypeVar('T')


class StackOverFlowExemption(Exception):
    pass


class ElementIsNotInTheEnd(Exception):
    pass


@dataclass
class StackNode(Generic[T]):  # Нода
    data: T
    prev_data: 'StackNode[T]' = None


class Stack(Generic[T]):  # Класс стека
    def __init__(self, max_size: Optional[int] = None) -> None:
        self._tail: Optional[StackNode[T]] = None
        self._length: int = 0
        self._max_size: Optional[int] = max_size

    def __str__(self) -> str:  # Вывод стека в функции print
        if self.is_empty():
            return "None"
        my_str = "("
        node = self._tail
        while node is not None:
            my_str += str(node.data) + ", "
            node = node.prev_data
        my_str = my_str[:-2]
        my_str += ")"
        return my_str

    def __iadd__(self, other: T) -> 'Stack':
        if self._max_size is not None and self._length >= self._max_size:
            raise StackOverFlowExemption("Стек переполнен")
        self.push(other)
        return self

    def __isub__(self, other: T) -> 'Stack':
        """
        Удаляет последний элемент стека, если он соответствует введённому значению
        :param other: Значение для сравнения с последним элементом стека
        """
        if not self.is_empty() and self.get_data() == other:
            self.pop()
            return self
        else:
            raise ElementIsNotInTheEnd

    def push(self, data: T) -> None:  # добавление в стек
        if self._max_size is not None and self._length >= self._max_size:
            raise StackOverFlowExemption("Стек переполнен")

        node = StackNode[T](data)
        if self.is_empty():
            self._tail = node
        else:
            last_node = self._tail
            node.prev_data = last_node
            self._tail = node
        self._length += 1

    def get_data(self) -> Optional[T]:  # получение данных о значении последнего элемента в стеке
        return self._tail.data if not self.is_empty() else None

    def is_empty(self) -> bool:  # Проверка, пуст ли стек
        return self._length == 0

    def __len__(self) -> int:  # Выдаёт длину стека
        return self._length

    def len(self) -> int:  # Выдаёт длину стека
        return self._length

    def pop(self) -> T:  # Выдаёт последний элемент и удаляет его из стека
        if self.is_empty():
            raise StackOverFlowExemption("Стек пустой")

        last_node = self._tail
        self._tail = last_node.prev_data
        last_node.prev_data = None
        self._length -= 1
        return last_node.data
