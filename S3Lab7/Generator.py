from random import randint


def generator(path_without_filename: str, quantity: int) -> None:
    for name in range(1, quantity + 1):
        with open(f"{path_without_filename}/{str(name)}.txt", "w") as file:
            for x in range(1000000):
                file.write(str(randint(1, 100)) + "\n")


generator("files", 50)
