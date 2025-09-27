# print(27 % 19 + 1)  # Вариант 9 (Номера 10 и 13)
from Number10 import counter
from Number13 import archiver


if __name__ == '__main__':

    puti = [f"files/{str(name)}.txt" for name in range(1, 10 + 1)]
    slovo = '88'
    print("Было найдено", counter(puti, slovo))

    put_papki = 'files'
    put_arhiva = 'archives/archive.zip'
    archiver(put_papki, put_arhiva)
