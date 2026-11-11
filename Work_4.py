def input_size():
    print("Функция ввода размера в разработке.")


def create_matrix():
    print("Функция создания массива в разработке.")


def view_matrix():
    print("Функция просмотра массива в разработке.")


def functions_menu():
    print("Подменю функций в разработке.")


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
            print("Выход...")
            break
        else:
            print("Неверный ввод")


main()