#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Численное интегрирование
Вычисление определённых интегралов методами трапеций и Симпсона
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def trapezoidal_rule(x_points, y_points):
    """
    Метод трапеций для вычисления интеграла

    Формула: ∫f(x)dx ≈ h/2 * [f(x₀) + 2*f(x₁) + 2*f(x₂) + ... + 2*f(xₙ₋₁) + f(xₙ)]

    Геометрически: сумма площадей трапеций под кривой
    Погрешность: O(h²)

    Аргументы:
        x_points: узлы разбиения
        y_points: значения функции в узлах

    Возвращает:
        Приближённое значение интеграла
    """
    n = len(x_points)

    if n < 2:
        return 0.0

    integral = 0.0

    # Суммируем площади трапеций
    for i in range(n - 1):
        h = x_points[i + 1] - x_points[i]
        # Площадь трапеции: h * (y₁ + y₂) / 2
        integral += h * (y_points[i] + y_points[i + 1]) / 2.0

    return integral


def simpsons_rule(x_points, y_points):
    """
    Метод Симпсона (парабол) для вычисления интеграла

    Формула для равномерной сетки:
    ∫f(x)dx ≈ h/3 * [f(x₀) + 4*f(x₁) + 2*f(x₂) + 4*f(x₃) + ... + f(xₙ)]

    Метод аппроксимирует функцию параболами на каждых двух отрезках
    Погрешность: O(h⁴)

    Требует нечётное количество узлов (чётное количество отрезков)

    Аргументы:
        x_points: узлы разбиения
        y_points: значения функции в узлах

    Возвращает:
        Приближённое значение интеграла
    """
    n = len(x_points)

    if n < 3:
        # Недостаточно точек, используем метод трапеций
        return trapezoidal_rule(x_points, y_points)

    # Проверяем равномерность сетки
    h = x_points[1] - x_points[0]
    is_uniform = all(abs((x_points[i + 1] - x_points[i]) - h) < 1e-10
                     for i in range(n - 1))

    if not is_uniform:
        # Для неравномерной сетки используем композитное правило
        return simpsons_composite(x_points, y_points)

    # Если чётное число точек (нечётное число отрезков),
    # применяем Симпсона до предпоследней точки, последний отрезок - трапецией
    if n % 2 == 0:
        n_simpson = n - 1
    else:
        n_simpson = n

    integral = y_points[0] + y_points[n_simpson - 1]

    # Суммируем с коэффициентами 4 и 2
    for i in range(1, n_simpson - 1):
        if i % 2 == 1:
            integral += 4 * y_points[i]
        else:
            integral += 2 * y_points[i]

    integral *= h / 3.0

    # Если осталась ещё одна точка, добавляем трапецией
    if n_simpson < n:
        integral += h * (y_points[n - 2] + y_points[n - 1]) / 2.0

    return integral


def simpsons_composite(x_points, y_points):
    """
    Композитное правило Симпсона для неравномерной сетки
    Применяем правило Симпсона к каждой паре отрезков
    """
    n = len(x_points)
    integral = 0.0

    i = 0
    while i < n - 2:
        # Берём три точки
        h1 = x_points[i + 1] - x_points[i]
        h2 = x_points[i + 2] - x_points[i + 1]

        # Правило Симпсона для неравномерной сетки
        integral += (h1 + h2) / 6.0 * (y_points[i] + 4 * y_points[i + 1] + y_points[i + 2])

        i += 2

    # Если осталась одна точка
    if i == n - 2:
        h = x_points[n - 1] - x_points[n - 2]
        integral += h * (y_points[n - 2] + y_points[n - 1]) / 2.0

    return integral


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 70)
    print("ЧИСЛЕННОЕ ИНТЕГРИРОВАНИЕ".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """Демонстрация: интеграл sin(x) от 0 до π, точное значение = 2"""
    print("Демонстрация: интеграл ∫sin(x)dx от 0 до π")
    print("Точное значение: 2.0")
    print()

    n = 11
    x_points = [i * math.pi / (n - 1) for i in range(n)]
    y_points = [math.sin(x) for x in x_points]

    return x_points, y_points, 2.0


def main():
    print_header()

    print("Выберите режим:")
    print("1. Ввести свои данные")
    print("2. Демонстрационный пример")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '2':
        x_points, y_points, exact_value = demo_mode()
    else:
        n = int(input("Количество точек (минимум 2): "))
        x_points, y_points = [], []
        print("\nВведите данные:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)
        exact_value = None

    print("\nМетод интегрирования:")
    print("1. Метод трапеций")
    print("2. Метод Симпсона (более точный)")

    method = input("Выбор (1/2): ").strip()

    if method == '1':
        integral = trapezoidal_rule(x_points, y_points)
        method_name = "Метод трапеций"
    else:
        integral = simpsons_rule(x_points, y_points)
        method_name = "Метод Симпсона"

    print("\n" + "=" * 70)
    print("РЕЗУЛЬТАТ".center(70))
    print("=" * 70)
    print(f"\n{method_name}")
    print(f"Интеграл ≈ {integral:.10f}")

    if exact_value is not None:
        error = abs(integral - exact_value)
        print(f"Точное значение: {exact_value:.10f}")
        print(f"Абсолютная ошибка: {error:.10e}")
        print(f"Относительная ошибка: {error / exact_value * 100:.6f}%")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
