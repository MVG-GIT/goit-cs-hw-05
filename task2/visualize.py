import matplotlib.pyplot as plt

def visualize_top_words(word_counts, top_n = 10):
    # перетворюємо dict → список пар і сортуємо за значеннями (спадання)
    sorted_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)
    top_words = sorted_words[:top_n]

    if not top_words:
        print("Немає даних для візуалізації.")
        return

    words, counts = zip(*top_words)

    plt.figure(figsize=(10, 6))
    plt.bar(words, counts)
    plt.title(f"Топ-{top_n} найчастіших слів")
    plt.xlabel("Слова")
    plt.ylabel("Частота")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
