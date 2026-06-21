if __name__ == "__main__":
    original = {1: "один", 2: "два", 3: "три", 4: "четыре", 5: "пять"}

    print("Исходный словарь:")
    print(original)

    reversed_dict = {}
    for key, value in original.items():
        reversed_dict[value] = key

    print("\nОбратный словарь:")
    print(reversed_dict)
