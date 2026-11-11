def input_size():
    print("Функция ввода размера в разработке.")


def create_matrix():
    print("Функция создания массива в разработке.")


def view_matrix():
    print("Функция просмотра массива в разработке.")


def functions_menu():
    while True:
        print("\n--- МЕНЮ ФУНКЦИЙ ---")
        print("1. Найдите сумму всех элементов, имеющих оба нечетных индекса")
        print("2. Вычислите сумму элементов каждого столбца и строки")
        print("3. Вычислить сумму элементов массива, расположенных выше главной диагонали")
        print("4. Найти количество отрицательных элементов массива, расположенных ниже главной диагонали")
        print("5. Поменять местами первый и последний столбец")
        print("0. Назад")

        choice = input("Выберите функцию: ")
        if choice == '0':
            break
        elif choice in ['1', '2', '3', '4', '5']:
            print(f"Функция {choice} пока в разработке")
        else:
            print("Неверный ввод")


def main():
    print("=== ГЛАВНОЕ МЕНЮ ===")
    while True:
        print("\n1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")
        if choice == '1':
            input_size()
        elif choice == '2':
            create_matrix()
        elif choice == '3':
            view_matrix()
        elif choice == '4':
            functions_menu()
        elif choice == '5':
            print("Выход4")
            break
        else:
            print("Неверный ввод")


main()