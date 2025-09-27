import unittest
import zipfile
import time
import os


from Number10 import counter, count_word_in_file, NotTxtFileException
from Number13 import archiver


class CounterTests(unittest.TestCase):

    def test_count_machine(self) -> None:
        paths = [f"{str(name)}.txt" for name in range(1, 50 + 1)]

        timer_start = time.time()
        count_async1 = counter(paths, "1")
        count_async2 = counter(paths, "2")
        count_async88 = counter(paths, "88")
        timer_async_end = time.time() - timer_start

        count_linear1 = []
        count_linear2 = []
        count_linear88 = []

        timer_start = time.time()
        for path in paths:
            cl1 = count_word_in_file(path, "1")
            cl2 = count_word_in_file(path, "2")
            cl88 = count_word_in_file(path, "88")

            count_linear1.append(cl1)
            count_linear2.append(cl2)
            count_linear88.append(cl88)

        count_linear1 = sum(count_linear1)
        count_linear2 = sum(count_linear2)
        count_linear88 = sum(count_linear88)

        timer_linear_end = time.time() - timer_start

        self.assertEqual(count_async1, count_linear1)
        self.assertEqual(count_async2, count_linear2)
        self.assertEqual(count_async88, count_linear88)
        print(f"Время работы асинхронной программы{timer_async_end}\n Время работы синхронной программы {timer_linear_end}")

    def test_count_word_in_file(self) -> None:
        self.assertEqual(count_word_in_file("small.txt", "1"), 5)

    def test_not_txt_file(self) -> None:
        self.assertRaises(NotTxtFileException, count_word_in_file, "UnitTest.py", "1")


class ArchiverTests(unittest.TestCase):

    def test_archiver(self) -> None:
        archiver("fileforarchive", "archives/archive.zip")
        self.assertTrue(os.path.isfile("archives/archive.zip"))

    def test_archive_quantity(self):

        # Открываем ZIP-архив для чтения
        with zipfile.ZipFile("archives/test_archive.zip", 'r') as zip_file:
            # Получаем список имен всех файлов в ZIP-архиве
            file_names = zip_file.namelist()
            # Выводим количество файлов в ZIP-архиве
            self.assertEqual(len(file_names), 20)

    @classmethod
    def tearDownClass(cls):

        file_path = 'archives/archive.zip'

        # Проверяем, существует ли файл
        if os.path.isfile(file_path):
            # Удаляем файл
            os.remove(file_path)
            print('Файл успешно удален')
        else:
            print('Файл не существует')
