if __name__ == "__main__":
    school = {"1а": 25, "1б": 24, "2б": 23, "6а": 27, "7в": 26}

    print("Исходный словарь:")
    print(school)

    school["1а"] = 28
    print("\nПосле изменения 1а:")
    print(school)

    school["3а"] = 22
    print("\nПосле добавления 3а:")
    print(school)

    del school["2б"]
    print("\nПосле удаления 2б:")
    print(school)

    print(f"\nОбщее количество: {sum(school.values())}")
