import numpy as np
import random

matrix = None
N = 0
M = 0

def input_size():
    global M, N
    print("\n--- Ввод размера массива ---")
    while True:
        try:
            m_input = int(input("Введите количество строк (M): "))
            n_input = int(input("Введите количество столбцов (N): "))
            if m_input > 0 and n_input > 0:
                M = m_input
                N = n_input
                print(f"Размер матрицы установлен: {M} x {N}")
                break
            else:
                print("Ошибка: размеры должны быть больше нуля.")
        except ValueError:
            print("Ошибка: нужно ввести целые числа.")


def create_matrix():
    global matrix, M, N
    if M == 0 or N == 0:
        print("\nСначала задайте размер массива (Пункт 1 главного меню)!")
        return

    print("\n--- Создание массива ---")
    print("1. Заполнить вручную")
    print("2. Заполнить случайными числами (от 0 до 100)")
    print("0. Назад")

    choice = input("Выберите способ: ")

    if choice == '1':
        print(f"Введите элементы матрицы {M}x{N} построчно:")
        temp_matrix = []
        for i in range(M):
            row = []
            for j in range(N):
                while True:
                    try:
                        val = int(input(f"Элемент [{i}][{j}]: "))
                        row.append(val)
                        break
                    except ValueError:
                        print("Нужно ввести целое число!")
            temp_matrix.append(row)
        matrix = np.array(temp_matrix)
        print("Массив успешно создан!")

    elif choice == '2':
        matrix = np.random.randint(0, 101, size=(M, N))
        print("Массив заполнен случайными числами!")

    elif choice == '0':
        return
    else:
        print("Неверный ввод.")


def view_matrix():
    global matrix
    print("\n--- Текущий массив ---")
    if matrix is None:
        print("Массив еще не создан!")
    else:
        print(matrix)


def task_4_odd_indices(matrix):
    print("\n--- Сумма элементов с нечетными индексами ---")
    odd_elements = matrix[1::2, 1::2]
    total_sum = np.sum(odd_elements)
    print(f"Сумма элементов с нечетными индексами [i][j]: {total_sum}")


def functions_menu():
    while True:
        print("\n--- МЕНЮ ФУНКЦИЙ ---")
        print("a. Найдите сумму всех элементов, имеющих оба нечетных индекса")
        print("b. Вычислите сумму элементов каждого столбца и строки")
        print("c. Вычислить сумму элементов массива, расположенных выше главной диагонали")
        print("d. Найти количество отрицательных элементов массива, расположенных ниже главной диагонали")
        print("e. Поменять местами первый и последний столбец")
        print("0. Назад")

        choice = input("Выберите функцию: ")
        if choice == '0':
            break
        elif choice == 'a':
            task_4_odd_indices(matrix)  # <--- ВЫЗОВ
        elif choice in ['b', 'c', 'd', 'e']:
            print(f"Задание {choice} пока в разработке")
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
            print("Выход")
            break
        else:
            print("Неверный ввод")


main()