#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Кубическая сплайн-интерполяция
Построение гладкой кривой через заданные точки с непрерывностью первой и второй производных
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def solve_tridiagonal(a, b, c, d):
    """
    Решение трёхдиагональной системы методом прогонки (метод Томаса)

    Система вида: a[i]*x[i-1] + b[i]*x[i] + c[i]*x[i+1] = d[i]

    Прямой ход: приведение к верхнетреугольному виду
    Обратный ход: вычисление решения
    """
    n = len(d)
    c_prime = [0.0] * n
    d_prime = [0.0] * n

    # Прямой ход
    c_prime[0] = c[0] / b[0]
    d_prime[0] = d[0] / b[0]

    for i in range(1, n):
        denom = b[i] - a[i] * c_prime[i - 1]
        c_prime[i] = c[i] / denom if i < n - 1 else 0
        d_prime[i] = (d[i] - a[i] * d_prime[i - 1]) / denom

    # Обратный ход
    x = [0.0] * n
    x[n - 1] = d_prime[n - 1]

    for i in range(n - 2, -1, -1):
        x[i] = d_prime[i] - c_prime[i] * x[i + 1]

    return x


def compute_cubic_spline_coefficients(x_points, y_points):
    """
    Вычисление коэффициентов кубического сплайна

    Для каждого интервала [x[i], x[i+1]] сплайн имеет вид:
    S_i(x) = a_i + b_i*(x-x_i) + c_i*(x-x_i)² + d_i*(x-x_i)³

    Условия:
    - Сплайн проходит через все точки
    - Непрерывность первой производной
    - Непрерывность второй производной
    - Граничные условия: естественный сплайн (вторая производная на концах = 0)

    Возвращает: списки коэффициентов a, b, c, d
    """
    n = len(x_points) - 1

    # Коэффициенты a - это просто значения в узлах
    a = y_points[:]

    # Шаги между узлами
    h = [x_points[i + 1] - x_points[i] for i in range(n)]

    # Составляем систему для нахождения вторых производных (коэффициентов c)
    # Используем естественные граничные условия (c[0] = c[n] = 0)

    # Для внутренних узлов составляем трёхдиагональную систему
    if n > 1:
        A = [h[i - 1] for i in range(1, n)]
        B = [2 * (h[i - 1] + h[i]) for i in range(1, n)]
        C = [h[i] for i in range(1, n)]
        D = [6 * ((y_points[i + 1] - y_points[i]) / h[i] -
                  (y_points[i] - y_points[i - 1]) / h[i - 1])
             for i in range(1, n)]

        # Решаем систему для внутренних узлов
        c_inner = solve_tridiagonal(A, B, C, D)

        # Добавляем граничные условия
        c = [0.0] + c_inner + [0.0]
    else:
        c = [0.0, 0.0]

    # Вычисляем коэффициенты b и d
    b = []
    d = []

    for i in range(n):
        b_i = (y_points[i + 1] - y_points[i]) / h[i] - h[i] * (2 * c[i] + c[i + 1]) / 6
        d_i = (c[i + 1] - c[i]) / (6 * h[i])
        b.append(b_i)
        d.append(d_i)

    return a, b, c, d


def evaluate_cubic_spline(x, x_points, coeffs):
    """
    Вычисление значения кубического сплайна в точке x

    Аргументы:
        x: точка вычисления
        x_points: узлы сплайна
        coeffs: кортеж (a, b, c, d) с коэффициентами
    """
    a, b, c, d = coeffs

    # Находим интервал
    i = 0
    for j in range(len(x_points) - 1):
        if x >= x_points[j] and x <= x_points[j + 1]:
            i = j
            break
    else:
        # Экстраполяция
        if x < x_points[0]:
            i = 0
        else:
            i = len(x_points) - 2

    # Вычисляем значение полинома
    dx = x - x_points[i]
    result = a[i] + b[i] * dx + c[i] * dx**2 + d[i] * dx**3

    return result


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 60)
    print("КУБИЧЕСКАЯ СПЛАЙН-ИНТЕРПОЛЯЦИЯ".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """Демонстрационный пример"""
    print("Демонстрация: сплайн для функции f(x) = sin(x)")
    print()

    x_points = [0, math.pi/4, math.pi/2, 3*math.pi/4, math.pi]
    y_points = [math.sin(x) for x in x_points]

    print("Узлы:")
    for i in range(len(x_points)):
        print(f"  ({x_points[i]:.4f}, {y_points[i]:.4f})")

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
    else:
        n = int(input("Количество точек (минимум 2): "))
        x_points, y_points = [], []
        print("\nВведите точки:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    print("\nВычисление коэффициентов сплайна...")
    coeffs = compute_cubic_spline_coefficients(x_points, y_points)

    print("\n" + "=" * 60)
    print("ВЫЧИСЛЕНИЕ ЗНАЧЕНИЙ".center(60))
    print("=" * 60)

    while True:
        user_input = input("\nВведите x (или 'q' для выхода): ").strip()
        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = evaluate_cubic_spline(x, x_points, coeffs)
            print(f"S({x}) = {y:.6f}")
        except:
            print("Ошибка ввода!")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
