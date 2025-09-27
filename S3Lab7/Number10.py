import asyncio
import concurrent.futures

# Приложение для подсчёта количества вхождений определённого
# слова в наборе текстовых файлов.
# Каждая задача отвечает за обработку одного файла.


class NotTxtFileException(Exception):
    pass


def count_word_in_file(file_path: str, word: str) -> int:
    if file_path.endswith('.txt'):
        with open(file_path, 'r') as file:
            content = file.read()
            quantity = content.count(word)
            return quantity
    else:
        raise NotTxtFileException


async def count_word_in_files(files_paths: list[str], word: str, loop: asyncio.get_running_loop) -> int:
    tasks = []
    executor = concurrent.futures.ThreadPoolExecutor()

    for file_path in files_paths:
        task = loop.run_in_executor(
            executor,
            count_word_in_file,
            file_path,
            word
        )
        tasks.append(task)

    counts = await asyncio.gather(*tasks)
    return sum(counts)


async def counter1(file_paths: list[str], word: str) -> int:
    loop = asyncio.get_running_loop()
    count = await count_word_in_files(file_paths, word, loop)
    return count


def counter(file_paths: list[str], word: str) -> int:
    count = asyncio.run(counter1(file_paths, word))
    return count
