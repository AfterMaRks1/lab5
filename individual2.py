import sys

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
            day = int(input("День рождения: "))
            month = int(input("Месяц рождения: "))
            year = int(input("Год рождения: "))

            person = {
                "surname": surname,
                "name": name,
                "zodiac": zodiac,
                "birthday": [day, month, year],
            }

            people.append(person)

            # Сортировка по дате рождения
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
