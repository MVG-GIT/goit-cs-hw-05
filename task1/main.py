import asyncio
from aiopath import AsyncPath
import argparse

from filefuncs import *



async def main():
    parser = argparse.ArgumentParser(description="Асинхронне сортування файлів за розширеннями.")
    parser.add_argument("source", help="Шлях до вихідної папки")
    parser.add_argument("output", help="Шлях до цільової папки")
    args = parser.parse_args()

    source_folder = AsyncPath(args.source)
    output_folder = AsyncPath(args.output)

    if not await source_folder.exists():
        print("Вихідна папка не існує.")
        return

    await read_folder(source_folder, output_folder)
    print("Сортування завершено!")



asyncio.run(main())
