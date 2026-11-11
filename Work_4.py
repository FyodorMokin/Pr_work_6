def main():
    print("=== ГЛАВНОЕ МЕНЮ ===")
    while True:
        print("\n1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")
        if choice == '5':
            print("Выход...")
            break
        else:
            print(f"Пункт {choice} пока в разработке")


main()