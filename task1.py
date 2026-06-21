if __name__ == "__main__":
    text = input("Введите строку: ")
    vowels = set("аеёиоуыэюяАЕЁИОУЫЭЮЯaeiouyAEIOUY")

    count = 0
    for char in text:
        if char in vowels:
            count += 1

    print(f"Количество гласных: {count}")
