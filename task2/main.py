
from visualize import *
from mapreduce import *


url = input("Введіть URL для аналізу тексту: ").strip()

try:
    print("Завантаження тексту...")
    text = get_text(url)

    print("Обробка тексту за допомогою MapReduce...")
    word_counts = map_reduce(text)

    print("Візуалізація результатів...")
    visualize_top_words(word_counts, top_n=10)

except Exception as e:
    print(f"Сталася помилка: {e}")

