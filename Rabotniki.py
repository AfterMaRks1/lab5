import sys
from datetime import date

# Инициализация списка работников
workers = []

while True:
    # Ввод команды от пользователя
    command = input("Введите команду (help для справки): ").strip().lower()

    if command == "add":
        # Ввод данных о работнике
        name = input("Введите Ф.И.О. работника: ").strip()
        post = input("Введите должность: ").strip()

        while True:
            year_str = input("Введите год начала работы: ").strip()
            if year_str.isdigit():
                year = int(year_str)
                break
            else:
                print("Год должен быть числом. Попробуйте снова.")

        # Создание словаря с данными работника
        worker = {
            "name": name,
            "post": post,
            "year": year,
        }

        # Добавить словарь в список
        workers.append(worker)

        # Отсортировать список по имени, если в нём больше одного элемента
        if len(workers) > 1:
            workers.sort(key=lambda item: item.get("name", ""))

        print("Работник успешно добавлен.")

    elif command == "list":
        # Заголовок таблицы
        line = "+{}+{}+{}+{}+".format("-" * 4, "-" * 30, "-" * 20, "-" * 8)
        print(line)
        print(
            "| {:^4} | {:^30} | {:^20} | {:^8} |".format(
                "#", "Ф.И.О.", "Должность", "Год"
            )
        )
        print(line)

        # Вывод данных о всех сотрудниках
        for idx, worker in enumerate(workers, 1):
            print(
                "| {:>4} | {:<30} | {:<20} | {:>8} |".format(
                    idx,
                    worker.get("name", ""),
                    worker.get("post", ""),
                    worker.get("year", 0),
                )
            )
        print(line)

    elif command.startswith("select "):
        # Получить текущую дату
        today = date.today()

        # Разбить команду на части для выделения значения стажа
        parts = command.split(" ", maxsplit=1)

        if len(parts) < 2 or not parts[1].isdigit():
            print("Некорректный формат команды. Используйте: select <число_лет>")
            continue

        # Получить требуемый стаж
        period = int(parts[1])

        # Инициализировать счётчик
        count = 0

        # Проверить сведения работников из списка
        for worker in workers:
            if today.year - worker.get("year", today.year) >= period:
                count += 1
                print("{:>4}: {}".format(count, worker.get("name", "")))

        # Если счётчик равен 0, то работники не найдены
        if count == 0:
            print("Работники с заданным стажем не найдены.")

    elif command == "help":
        # Вывести справку о работе с программой
        print("Список команд:\n")
        print("add — добавить работника;")
        print("list - вывести список работников;")
        print("select <стаж> - запросить работников со стажем;")
        print("help - отобразить справку;")
        print("exit – завершить работу с программой.")

    elif command == "exit":
        print("Завершение работы программы.")
        break

    else:
        print(f"Неизвестная команда {command}", file=sys.stderr)
