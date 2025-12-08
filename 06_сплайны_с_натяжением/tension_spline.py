#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Сплайны с натяжением (Tension Splines)
Модификация кубических сплайнов с параметром натяжения для контроля гладкости
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def tension_spline_interpolation(x_points, y_points, x_eval, tension=0.0):
    """
    Интерполяция сплайном с натяжением

    Параметр натяжения τ (tension) контролирует поведение сплайна:
    - τ = 0: обычный кубический сплайн (гладкий)
    - τ > 0: сплайн "натягивается", приближаясь к ломаной
    - τ → ∞: сплайн становится кусочно-линейным

    Упрощённая реализация: используем взвешенную комбинацию
    кубического сплайна и линейной интерполяции

    Аргументы:
        x_points: узлы интерполяции
        y_points: значения в узлах
        x_eval: точка вычисления
        tension: параметр натяжения (0 ≤ τ ≤ 10)

    Возвращает:
        Значение сплайна в точке x_eval
    """
    # Нормализуем параметр натяжения
    tau = max(0.0, min(tension, 10.0))

    # Находим интервал
    i = find_interval(x_eval, x_points)

    if i < 0:
        i = 0
    if i >= len(x_points) - 1:
        i = len(x_points) - 2

    x0, x1 = x_points[i], x_points[i + 1]
    y0, y1 = y_points[i], y_points[i + 1]

    # Нормированное положение внутри интервала [0, 1]
    t = (x_eval - x0) / (x1 - x0) if x1 != x0 else 0.0

    # Линейная интерполяция
    y_linear = (1 - t) * y0 + t * y1

    # Кубическая интерполяция (эрмитова с оценкой производных)
    # Оцениваем производные в узлах
    m0 = estimate_derivative(x_points, y_points, i)
    m1 = estimate_derivative(x_points, y_points, i + 1)

    h = x1 - x0

    # Кубический эрмитов сплайн
    h00 = 2*t**3 - 3*t**2 + 1
    h10 = t**3 - 2*t**2 + t
    h01 = -2*t**3 + 3*t**2
    h11 = t**3 - t**2

    y_cubic = h00 * y0 + h10 * h * m0 + h01 * y1 + h11 * h * m1

    # Взвешенная комбинация: при увеличении натяжения больше вес линейной
    weight_linear = tau / 10.0
    weight_cubic = 1.0 - weight_linear

    y_result = weight_cubic * y_cubic + weight_linear * y_linear

    return y_result


def find_interval(x, x_points):
    """Поиск интервала, содержащего точку x"""
    for i in range(len(x_points) - 1):
        if x_points[i] <= x <= x_points[i + 1]:
            return i
    if x < x_points[0]:
        return 0
    return len(x_points) - 2


def estimate_derivative(x_points, y_points, i):
    """
    Оценка производной в узле i

    Используем центральную разность для внутренних точек
    и односторонние разности для граничных
    """
    n = len(x_points)

    if i == 0:
        # Правая разность
        h = x_points[1] - x_points[0]
        return (y_points[1] - y_points[0]) / h
    elif i == n - 1:
        # Левая разность
        h = x_points[n - 1] - x_points[n - 2]
        return (y_points[n - 1] - y_points[n - 2]) / h
    else:
        # Центральная разность
        h1 = x_points[i] - x_points[i - 1]
        h2 = x_points[i + 1] - x_points[i]
        return ((y_points[i] - y_points[i - 1]) / h1 +
                (y_points[i + 1] - y_points[i]) / h2) / 2.0


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 70)
    print("СПЛАЙНЫ С НАТЯЖЕНИЕМ".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """Демонстрация"""
    print("Демонстрация: интерполяция функции с осцилляциями")
    print("Точки: [(0,0), (1,1), (2,-1), (3,1), (4,0)]")
    print()

    x_points = [0, 1, 2, 3, 4]
    y_points = [0, 1, -1, 1, 0]

    return x_points, y_points


def main():
    print_header()

    print("Выберите режим:")
    print("1. Демонстрационный пример")
    print("2. Ввести свои данные")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '1':
        x_points, y_points = demo_mode()
    else:
        n = int(input("Количество точек (минимум 2): "))
        x_points, y_points = [], []
        print("\nВведите точки:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    print("\nПараметр натяжения τ:")
    print("  τ = 0:  обычный кубический сплайн (гладкий)")
    print("  τ = 5:  средняя натяжение")
    print("  τ = 10: максимальное натяжение (почти ломаная)")

    tension = float(input("\nВведите τ (0-10): ") or "0")

    print("\n" + "=" * 70)
    print("ВЫЧИСЛЕНИЕ ЗНАЧЕНИЙ".center(70))
    print("=" * 70)

    while True:
        user_input = input("\nВведите x (или 'q' для выхода): ").strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = tension_spline_interpolation(x_points, y_points, x, tension)
            print(f"S({x}) = {y:.6f}")
        except:
            print("Ошибка ввода!")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
