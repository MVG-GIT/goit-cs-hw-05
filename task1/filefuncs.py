import aioshutil
import logging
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
        
        await target_dir.mkdir(parents=True, exist_ok=True)

        target_path = target_dir / file_path.name

        await aioshutil.copy(file_path, target_path)

    except Exception as e:
        logging.error(f"Помилка копіювання {file_path}: {e}")



async def read_folder(source_folder, output_folder):
    tasks = []

    try:
        async for entry in source_folder.iterdir():
            if await entry.is_dir():
                await read_folder(entry, output_folder)
            elif await entry.is_file():
                tasks.append(asyncio.create_task(copy_file(entry, output_folder)))
    except Exception as e:
        logging.error(f"Помилка читання папки {source_folder}: {e}")

    if tasks:
        await asyncio.gather(*tasks)