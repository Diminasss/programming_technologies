import unittest
from statistics import mean
from main import long_str_from_file, numbers_params


class TestLongStrFromFile(unittest.TestCase):
    def test_long_str_from_file(self):
        # Тестируем функцию long_str_from_file на файле с тремя строками разной длины
        with open("test_file.txt", "w", encoding="utf-8") as file:
            file.write("Hello\n")
            file.write("World\n")
            file.write("Longest string\n")

        result = long_str_from_file("test_file.txt")
        self.assertEqual(result, ("Longest string", 14))


class TestNumbersParams(unittest.TestCase):
    def test_numbers_params(self):
        # Тестируем функцию numbers_params на файле с числами
        with open("test_numbers.txt", "w", encoding="utf-8") as file:
            file.write("1 2 3 4 5\n")

        result = numbers_params("test_numbers.txt")
        expected_result = {
            "average_value": mean([1, 2, 3, 4, 5]),
            "sum_value": sum([1, 2, 3, 4, 5]),
            "max_value": max([1, 2, 3, 4, 5]),
            "min_value": min([1, 2, 3, 4, 5])
        }
        self.assertEqual(result, expected_result)


if __name__ == '__main__':
    unittest.main()
