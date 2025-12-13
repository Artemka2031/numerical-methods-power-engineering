#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Интерполяция полиномами Чебышева
Использование ортогональных полиномов для минимизации ошибки интерполяции
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def chebyshev_nodes(n, a=-1, b=1):
    """
    Узлы Чебышева на отрезке [a, b]

    Формула: x_k = cos((2k+1)π/(2n)) для k=0,1,...,n-1
    Эти узлы минимизируют эффект Рунге

    Преобразование на [a, b]: x = (a+b)/2 + (b-a)/2 * cos(...)
    """
    nodes = []
    for k in range(n):
        # Узлы Чебышева на [-1, 1]
        theta = (2 * k + 1) * math.pi / (2 * n)
        x_cheb = math.cos(theta)

        # Преобразование на [a, b]
        x = (a + b) / 2.0 + (b - a) / 2.0 * x_cheb
        nodes.append(x)

    return nodes


def chebyshev_polynomial(n, x):
    """
    Вычисление полинома Чебышева T_n(x) с помощью рекуррентного соотношения

    T_0(x) = 1
    T_1(x) = x
    T_{n+1}(x) = 2x*T_n(x) - T_{n-1}(x)

    Аргументы:
        n: степень полинома
        x: точка вычисления (должна быть в [-1, 1])

    Возвращает:
        значение T_n(x)
    """
    if n == 0:
        return 1.0
    elif n == 1:
        return x

    # Рекуррентное вычисление
    T_prev = 1.0  # T_0
    T_curr = x    # T_1

    for i in range(2, n + 1):
        T_next = 2 * x * T_curr - T_prev
        T_prev = T_curr
        T_curr = T_next

    return T_curr


def chebyshev_interpolation(x_nodes, y_nodes, x, a=-1, b=1):
    """
    Интерполяция полиномами Чебышева

    Вычисляем коэффициенты разложения по полиномам Чебышева,
    затем оцениваем полином в точке x

    Примечание: это упрощённая реализация через прямое суммирование
    """
    n = len(x_nodes)

    # Преобразуем x в [-1, 1]
    x_normalized = 2 * (x - a) / (b - a) - 1

    # Используем интерполяционный полином Лагранжа с узлами Чебышева
    # (более простой подход для демонстрации)
    result = 0.0

    for i in range(n):
        # Базисный полином Лагранжа
        L_i = 1.0
        x_i_norm = 2 * (x_nodes[i] - a) / (b - a) - 1

        for j in range(n):
            if j != i:
                x_j_norm = 2 * (x_nodes[j] - a) / (b - a) - 1
                L_i *= (x_normalized - x_j_norm) / (x_i_norm - x_j_norm)

        result += y_nodes[i] * L_i

    return result


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 70)
    print("ИНТЕРПОЛЯЦИЯ ПОЛИНОМАМИ ЧЕБЫШЕВА".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """Демонстрация: интерполяция функции Рунге"""
    print("Демонстрация: функция Рунге f(x) = 1/(1 + 25x²) на [-1, 1]")
    print("Эта функция показывает эффект Рунге при равномерных узлах.")
    print("Узлы Чебышева минимизируют этот эффект.")
    print()

    n = 9
    a, b = -1, 1

    # Узлы Чебышева
    x_nodes = chebyshev_nodes(n, a, b)

    # Функция Рунге
    runge = lambda x: 1.0 / (1.0 + 25 * x**2)
    y_nodes = [runge(x) for x in x_nodes]

    print(f"Количество узлов: {n}")
    print("\nУзлы Чебышева:")
    for i, (x, y) in enumerate(zip(x_nodes, y_nodes)):
        print(f"  x[{i}] = {x:7.4f},  f(x) = {y:7.4f}")

    return x_nodes, y_nodes, a, b, runge


def custom_mode():
    """Пользовательский режим"""
    n = int(input("Количество узлов (рекомендуется 7-11): "))

    a = float(input("Начало отрезка a: "))
    b = float(input("Конец отрезка b: "))

    print("\nВычисляю узлы Чебышева...")
    x_nodes = chebyshev_nodes(n, a, b)

    print("\nВведите значения функции в узлах Чебышева:")
    y_nodes = []
    for i, x in enumerate(x_nodes):
        y = float(input(f"  f({x:.4f}) = "))
        y_nodes.append(y)

    return x_nodes, y_nodes, a, b, None


def main():
    print_header()

    print("Выберите режим:")
    print("1. Демонстрационный пример (функция Рунге)")
    print("2. Пользовательская функция")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '1':
        x_nodes, y_nodes, a, b, exact_func = demo_mode()
    else:
        x_nodes, y_nodes, a, b, exact_func = custom_mode()

    print("\n" + "=" * 70)
    print("ВЫЧИСЛЕНИЕ ЗНАЧЕНИЙ".center(70))
    print("=" * 70)

    while True:
        user_input = input(f"\nВведите x ∈ [{a}, {b}] (или 'q' для выхода): ").strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)

            if x < a or x > b:
                print(f"Предупреждение: x вне отрезка [{a}, {b}]")

            y_interp = chebyshev_interpolation(x_nodes, y_nodes, x, a, b)

            print(f"P({x}) ≈ {y_interp:.10f}")

            if exact_func:
                y_exact = exact_func(x)
                error = abs(y_interp - y_exact)
                print(f"Точное значение: {y_exact:.10f}")
                print(f"Ошибка: {error:.10e}")

        except ValueError:
            print("Ошибка ввода!")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
