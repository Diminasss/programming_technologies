import os
import asyncio
import zipfile


# Напишите асинхронное приложение для архивирования файлов в заданной директории.
# На каждый файл заводите отдельную задачу.


def archive_file(file_path: str, archive: zipfile.ZipFile):
    with open(file_path, 'rb') as file:
        content = file.read()
        archive.writestr(os.path.basename(file_path), content)


async def archive_files(directory_path: str, archive_path: str):
    files_paths = [os.path.join(directory_path, file_name) for file_name in os.listdir(directory_path) if os.path.isfile(os.path.join(directory_path, file_name))]

    with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as archive:
        for file_path in files_paths:
            await asyncio.get_running_loop().run_in_executor(None, archive_file, file_path, archive)


async def archiver1(directory_path: str, archive_path: str):

    await archive_files(directory_path, archive_path)
    print(f'Файлы из "{directory_path}" были архивированы в "{archive_path}".')


def archiver(directory_path: str, archive_path: str):
    asyncio.run(archiver1(directory_path, archive_path))
