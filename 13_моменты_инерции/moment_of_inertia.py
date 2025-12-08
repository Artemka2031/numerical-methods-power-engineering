#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Вычисление моментов инерции профилей с использованием полиномов Чебышева
Аппроксимация контура профиля и численное интегрирование
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def chebyshev_nodes(n, a, b):
    """Узлы Чебышева на отрезке [a, b]"""
    nodes = []
    for k in range(n):
        theta = (2 * k + 1) * math.pi / (2 * n)
        x_cheb = math.cos(theta)
        x = (a + b) / 2.0 + (b - a) / 2.0 * x_cheb
        nodes.append(x)
    return nodes


def fit_profile_polynomial(x_points, y_points):
    """
    Аппроксимация профиля полиномом через точки

    Используем простой метод: полином Лагранжа для аппроксимации
    границы профиля
    """
    def polynomial(x):
        result = 0.0
        for i in range(len(x_points)):
            L_i = 1.0
            for j in range(len(x_points)):
                if j != i:
                    L_i *= (x - x_points[j]) / (x_points[i] - x_points[j])
            result += y_points[i] * L_i
        return result

    return polynomial


def compute_moment_of_inertia_Ix(x_points, y_points, n_integration=100):
    """
    Вычисление момента инерции относительно оси X

    Формула: Ix = ∫∫ y² dA

    Для профиля, заданного функцией y(x):
    Ix ≈ ∫ y³(x) dx

    Аргументы:
        x_points: x-координаты точек профиля
        y_points: y-координаты точек профиля
        n_integration: количество точек для численного интегрирования

    Возвращает:
        Приближённое значение Ix
    """
    # Аппроксимируем профиль полиномом
    y_func = fit_profile_polynomial(x_points, y_points)

    # Границы интегрирования
    a = min(x_points)
    b = max(x_points)

    # Численное интегрирование методом трапеций
    h = (b - a) / n_integration
    integral = 0.0

    for i in range(n_integration + 1):
        x = a + i * h
        y = y_func(x)

        # Вклад в момент инерции: y³
        if i == 0 or i == n_integration:
            weight = 0.5
        else:
            weight = 1.0

        integral += weight * y**3

    integral *= h

    return integral


def compute_moment_of_inertia_Iy(x_points, y_points, n_integration=100):
    """
    Вычисление момента инерции относительно оси Y

    Формула: Iy ≈ ∫ x² * y(x) dx
    """
    y_func = fit_profile_polynomial(x_points, y_points)

    a = min(x_points)
    b = max(x_points)

    h = (b - a) / n_integration
    integral = 0.0

    for i in range(n_integration + 1):
        x = a + i * h
        y = y_func(x)

        if i == 0 or i == n_integration:
            weight = 0.5
        else:
            weight = 1.0

        integral += weight * x**2 * y

    integral *= h

    return integral


def compute_polar_moment(x_points, y_points, n_integration=100):
    """
    Полярный момент инерции: Ip = Ix + Iy
    """
    Ix = compute_moment_of_inertia_Ix(x_points, y_points, n_integration)
    Iy = compute_moment_of_inertia_Iy(x_points, y_points, n_integration)

    return Ix + Iy


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 70)
    print("ВЫЧИСЛЕНИЕ МОМЕНТОВ ИНЕРЦИИ".center(70))
    print("С использованием полиномов Чебышева".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """Демонстрация: прямоугольный профиль"""
    print("Демонстрация: прямоугольный профиль")
    print("Ширина b = 2, высота h = 1")
    print()

    # Прямоугольник: от -1 до 1 по X, высота 1
    x_points = [-1, -0.5, 0, 0.5, 1]
    y_points = [1, 1, 1, 1, 1]  # Постоянная высота

    print("Теоретические значения:")
    b, h = 2, 1
    Ix_exact = b * h**3 / 3  # Для прямоугольника относительно основания
    print(f"  Ix (теор.) ≈ {Ix_exact:.6f}")

    return x_points, y_points


def custom_mode():
    """Пользовательский режим"""
    print("Типы профилей:")
    print("1. Ввести точки вручную")
    print("2. Параболический профиль y = a*x² + b")

    choice = input("\nВыбор (1/2): ").strip()

    if choice == '2':
        a = float(input("Коэффициент a: "))
        b = float(input("Коэффициент b: "))
        x_min = float(input("x_min: "))
        x_max = float(input("x_max: "))

        n = 7
        x_points = chebyshev_nodes(n, x_min, x_max)
        y_points = [a * x**2 + b for x in x_points]

    else:
        n = int(input("\nКоличество точек профиля: "))
        x_points, y_points = [], []
        print("\nВведите координаты точек профиля:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    return x_points, y_points


def main():
    print_header()

    print("Выберите режим:")
    print("1. Демонстрационный пример")
    print("2. Пользовательский профиль")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '1':
        x_points, y_points = demo_mode()
    else:
        x_points, y_points = custom_mode()

    print("\nПрофиль (точки):")
    for i, (x, y) in enumerate(zip(x_points, y_points)):
        print(f"  ({x:7.4f}, {y:7.4f})")

    print("\nВычисление моментов инерции...")

    n_integration = int(input("Количество точек интегрирования (100-1000): ") or "100")

    Ix = compute_moment_of_inertia_Ix(x_points, y_points, n_integration)
    Iy = compute_moment_of_inertia_Iy(x_points, y_points, n_integration)
    Ip = Ix + Iy

    print("\n" + "=" * 70)
    print("РЕЗУЛЬТАТЫ".center(70))
    print("=" * 70)
    print(f"\nМомент инерции относительно оси X:  Ix = {Ix:.10f}")
    print(f"Момент инерции относительно оси Y:  Iy = {Iy:.10f}")
    print(f"Полярный момент инерции:            Ip = {Ip:.10f}")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
