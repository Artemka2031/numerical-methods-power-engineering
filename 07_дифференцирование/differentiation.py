#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Численное дифференцирование
Вычисление производных методом конечных разностей
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def derivative_forward(x_points, y_points):
    """
    Правая (вперёд) разность: f'(x_i) ≈ (f(x_{i+1}) - f(x_i)) / h

    Используется для начальных точек
    Погрешность O(h)
    """
    n = len(x_points)
    derivatives = [0.0] * n

    for i in range(n - 1):
        h = x_points[i + 1] - x_points[i]
        derivatives[i] = (y_points[i + 1] - y_points[i]) / h

    # Последняя точка - экстраполяция
    derivatives[n - 1] = derivatives[n - 2]

    return derivatives


def derivative_backward(x_points, y_points):
    """
    Левая (назад) разность: f'(x_i) ≈ (f(x_i) - f(x_{i-1})) / h

    Используется для конечных точек
    Погрешность O(h)
    """
    n = len(x_points)
    derivatives = [0.0] * n

    # Первая точка - экстраполяция
    derivatives[0] = 0.0

    for i in range(1, n):
        h = x_points[i] - x_points[i - 1]
        derivatives[i] = (y_points[i] - y_points[i - 1]) / h

    # Вычисляем для первой точки
    derivatives[0] = derivatives[1]

    return derivatives


def derivative_central(x_points, y_points):
    """
    Центральная разность: f'(x_i) ≈ (f(x_{i+1}) - f(x_{i-1})) / (2h)

    Наиболее точный метод для внутренних точек
    Погрешность O(h²)
    """
    n = len(x_points)
    derivatives = [0.0] * n

    # Первая точка: правая разность
    h0 = x_points[1] - x_points[0]
    derivatives[0] = (y_points[1] - y_points[0]) / h0

    # Внутренние точки: центральная разность
    for i in range(1, n - 1):
        h = (x_points[i + 1] - x_points[i - 1]) / 2.0
        derivatives[i] = (y_points[i + 1] - y_points[i - 1]) / (2.0 * h)

    # Последняя точка: левая разность
    h_last = x_points[n - 1] - x_points[n - 2]
    derivatives[n - 1] = (y_points[n - 1] - y_points[n - 2]) / h_last

    return derivatives


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 70)
    print("ЧИСЛЕННОЕ ДИФФЕРЕНЦИРОВАНИЕ".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """Демонстрация: производная sin(x), которая должна быть cos(x)"""
    print("Демонстрация: дифференцирование f(x) = sin(x)")
    print("Точная производная: f'(x) = cos(x)")
    print()

    x_points = [i * 0.2 for i in range(16)]
    y_points = [math.sin(x) for x in x_points]

    return x_points, y_points


def main():
    print_header()

    print("Выберите режим:")
    print("1. Ввести свои данные")
    print("2. Демонстрационный пример")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '2':
        x_points, y_points = demo_mode()
        exact_derivatives = [math.cos(x) for x in x_points]
    else:
        n = int(input("Количество точек (минимум 2): "))
        x_points, y_points = [], []
        print("\nВведите данные:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)
        exact_derivatives = None

    print("\nМетод дифференцирования:")
    print("1. Правая разность")
    print("2. Левая разность")
    print("3. Центральная разность (рекомендуется)")

    method = input("Выбор (1/2/3): ").strip()

    if method == '1':
        derivatives = derivative_forward(x_points, y_points)
    elif method == '2':
        derivatives = derivative_backward(x_points, y_points)
    else:
        derivatives = derivative_central(x_points, y_points)

    print("\n" + "=" * 70)
    print("РЕЗУЛЬТАТЫ".center(70))
    print("=" * 70)

    if exact_derivatives:
        print(f"\n{'x':>10} {'f(x)':>12} {'f\\'(x) числ.':>15} {'f\\'(x) точн.':>15} {'Ошибка':>12}")
        print("-" * 68)
        for i in range(len(x_points)):
            error = abs(derivatives[i] - exact_derivatives[i])
            print(f"{x_points[i]:10.4f} {y_points[i]:12.6f} {derivatives[i]:15.6f} "
                  f"{exact_derivatives[i]:15.6f} {error:12.6e}")
    else:
        print(f"\n{'x':>10} {'f(x)':>12} {'f\\'(x)':>15}")
        print("-" * 40)
        for i in range(len(x_points)):
            print(f"{x_points[i]:10.4f} {y_points[i]:12.6f} {derivatives[i]:15.6f}")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
