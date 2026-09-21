import sys


def input_int(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Число должно быть не меньше {min_value}!")
                continue
            if max_value is not None and value > max_value:
                print(f"Число должно быть не больше {max_value}!")
                continue
            return value
        except ValueError:
            print("Ошибка! Введите целое число.")


if __name__ == "__main__":
    people = []

    while True:
        print("\n--- Меню ---")
        print("1. Добавить человека")
        print("2. Вывести список (по датам рождения)")
        print("3. Найти по фамилии")
        print("4. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            surname = input("Фамилия: ")
            name = input("Имя: ")
            zodiac = input("Знак Зодиака: ")
            day = input_int("День рождения: ", 1, 31)
            month = input_int("Месяц рождения: ", 1, 12)
            year = input_int("Год рождения: ", 1900, 2100)

            person = {
                "surname": surname,
                "name": name,
                "zodiac": zodiac,
                "birthday": [day, month, year],
            }

            people.append(person)
            people.sort(
                key=lambda x: (x["birthday"][2], x["birthday"][1], x["birthday"][0])
            )
            print("Человек добавлен!")

        elif choice == "2":
            if not people:
                print("Список пуст!")
            else:
                print("\nСписок людей (по датам рождения):")
                for p in people:
                    print(
                        f"{p['surname']} {p['name']}, {p['zodiac']}, "
                        f"{p['birthday'][0]}.{p['birthday'][1]}.{p['birthday'][2]}"
                    )

        elif choice == "3":
            surname = input("Введите фамилию для поиска: ")
            found = False
            for p in people:
                if p["surname"].lower() == surname.lower():
                    print(
                        f"\nНайден: {p['surname']} {p['name']}, {p['zodiac']}, "
                        f"{p['birthday'][0]}.{p['birthday'][1]}.{p['birthday'][2]}"
                    )
                    found = True
            if not found:
                print("Человек с такой фамилией не найден!")

        elif choice == "4":
            print("Выход из программы.")
            break

        else:
            print("Неверный выбор! Попробуйте снова.")
