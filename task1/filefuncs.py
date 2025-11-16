import os
import shutil
import logging
from pathlib import Path
import asyncio

# логування
logging.basicConfig(
    filename='file_sorter.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)



async def copy_file(file_path, output_folder):
    try:
        ext = file_path.suffix.lower().lstrip('.') or "no_extension"
        target_dir = output_folder / ext
        target_dir.mkdir(parents=True, exist_ok=True)

        target_path = target_dir / file_path.name

        # копіювання у треді, щоб не блокувати loop
        await asyncio.to_thread(shutil.copy2, file_path, target_path)

    except Exception as e:
        logging.error(f"Помилка копіювання {file_path}: {e}")



async def read_folder(source_folder, output_folder):
    try:
        # scandir у треді → повертає звичайний список DirEntry
        entries = await asyncio.to_thread(lambda: list(os.scandir(source_folder)))
    except Exception as e:
        logging.error(f"Помилка читання папки {source_folder}: {e}")
        return

    tasks = []

    for entry in entries:
        path = Path(entry.path)

        if entry.is_dir():
            # рекурсія
            await read_folder(path, output_folder)

        elif entry.is_file():
            tasks.append(asyncio.create_task(copy_file(path, output_folder)))

    if tasks:
        await asyncio.gather(*tasks)