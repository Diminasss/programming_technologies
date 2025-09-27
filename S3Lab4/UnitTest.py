import unittest

from Stack import Stack, StackOverFlowExemption, ElementIsNotInTheEnd
from Car import Car


class CarUnitTest(unittest.TestCase):
    def test_add(self) -> None:
        auto = Car("Toyota", 0)
        auto = auto + 20
        self.assertEqual(auto.get_speed(), 20)
        auto = auto + 1.2
        self.assertEqual(auto.get_speed(), 21.2)
        self.assertRaises(TypeError, lambda: auto + "a")

    def test_sub(self) -> None:
        auto = Car("Toyota", 150)
        auto = auto - 22
        self.assertEqual(auto.get_speed(), 128)
        auto = auto - 1.9
        self.assertEqual(auto.get_speed(), 126.1)
        self.assertRaises(TypeError, lambda: auto - "a")

    def test_str(self) -> None:
        auto = Car("Toyota", 150)
        self.assertEqual(str(auto), "Автомобиль: Toyota, Скорость: 150")

    def test_init(self) -> None:
        auto = Car("Toyota", 220)
        self.assertEqual(auto.get_model(), "Toyota")
        self.assertEqual(auto.get_speed(), 220)

    def test_distance(self) -> None:
        auto = Car("Toyota", 150)
        self.assertEqual(auto.distance(5), 750)
        self.assertRaises(TypeError, lambda: auto.distance(None))


class StackUnitTest(unittest.TestCase):
    def test_push_and_pop(self):
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        self.assertTrue(stack.is_empty())

    def test_push_overflow(self):
        stack = Stack(max_size=2)
        stack.push(1)
        stack.push(2)
        with self.assertRaises(StackOverFlowExemption):
            stack.push(3)

    def test_remove_last_if_equals(self):
        my_stack = Stack()
        my_stack.push(1)
        my_stack.push(2)
        my_stack.push(3)
        my_stack -= 3
        self.assertEqual(my_stack.pop(), 2)
        self.assertEqual(my_stack.pop(), 1)

    def test_remove_last_if_equals_not_in_end(self):
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        with self.assertRaises(ElementIsNotInTheEnd):
            stack -= 2

    def test_len(self):
        stack = Stack()
        stack.push(1)
        stack.push(2)
        self.assertEqual(len(stack), 2)
        stack.pop()
        self.assertEqual(len(stack), 1)
        stack.pop()
        self.assertEqual(len(stack), 0)

    def test_str(self):
        stack = Stack()
        stack.push(1)
        stack.push(2)
        self.assertEqual(str(stack), "(2, 1)")
        stack.pop()
        self.assertEqual(str(stack), "(1)")
        stack.pop()
        self.assertEqual(str(stack), "None")

    def test_is_empty(self):
        stack = Stack()
        self.assertTrue(stack.is_empty())
        stack.push(1)
        self.assertFalse(stack.is_empty())

    def test_max_size_none(self):
        stack = Stack()
        self.assertIsNone(stack._max_size)


if __name__ == "__main__":
    unittest.main()
