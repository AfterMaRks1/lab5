if __name__ == "__main__":
    # Универсальное множество (все буквы от a до z)
    U = set("abcdefghijklmnopqrstuvwxyz")

    # Заданные множества
    A = {"b", "e", "g", "h", "k", "s"}
    B = {"c", "g", "p", "q"}
    C = {"f", "g", "s", "x", "y", "z"}
    D = {"a", "c", "d", "g", "u", "v", "z"}

    print("Множества:")
    print(f"A = {A}")
    print(f"B = {B}")
    print(f"C = {C}")
    print(f"D = {D}")
    print(f"U = {U}\n")

    # X = (A ∪ B) ∩ C
    A_union_B = A | B
    X = A_union_B & C

    # Y = (¬A ∩ D) ∪ (C \ B))
    not_A = U - A
    not_A_intersect_D = not_A & D
    C_minus_B = C - B
    Y = not_A_intersect_D | C_minus_B

    print("Результаты:")
    print(f"A U B = {A_union_B}")
    print(f"¬A (дополнение A) = {not_A}")
    print(f"X = (A U B) ∩ C = {X}")
    print(f"¬A ∩ D = {not_A_intersect_D}")
    print(
        f"C \ B = {C_minus_B}"
    )  # Исправлено: использован пробел вместо обратного слеша
    print(f"Y = (¬A ∩ D) U (C \ B) = {Y}")  # Исправлено
