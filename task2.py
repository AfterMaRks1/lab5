if __name__ == "__main__":
    str1 = input("Введите первую строку: ")
    str2 = input("Введите вторую строку: ")

    common = set(str1) & set(str2)

    if common:
        print(f"Общие символы: {sorted(common)}")
        print(f"Количество: {len(common)}")
    else:
        print("Общих символов нет")
