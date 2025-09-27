# 6, 7
from statistics import mean


def long_str_from_file(filename: str) -> tuple[str, int]:
    with open(filename, "r", encoding="utf-8") as file:

        max_length: int = 0
        super_string: str = ""

        for line in file:
            line = line.strip()
            length = len(line)
            if length > max_length:
                max_length = length
                super_string = line
        return super_string, max_length


def numbers_params(filename: str):
    with open(filename, "r", encoding="utf-8") as file:
        data = [int(x) for x in file.read().split()]

        average_value: int = mean(data)
        sum_value: int = sum(data)
        max_value: int = max(data)
        min_value: int = min(data)

        return {"average_value": average_value, "sum_value": sum_value, "max_value": max_value, "min_value": min_value}
