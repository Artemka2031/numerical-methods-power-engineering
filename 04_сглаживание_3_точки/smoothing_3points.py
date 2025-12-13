#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Сглаживание данных по 3 точкам
Локальное сглаживание с использованием скользящего окна из 3 точек
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def smooth_3points(y_points):
    """
    Сглаживание данных методом скользящего среднего по 3 точкам

    Для каждой внутренней точки i вычисляется среднее:
    y_smoothed[i] = (y[i-1] + y[i] + y[i+1]) / 3

    Граничные точки остаются без изменений

    Аргументы:
        y_points: список значений для сглаживания

    Возвращает:
        Список сглаженных значений
    """
    n = len(y_points)

    if n < 3:
        return y_points[:]  # Недостаточно точек для сглаживания

    smoothed = [0.0] * n

    # Первая точка остаётся без изменений
    smoothed[0] = y_points[0]

    # Сглаживание внутренних точек
    for i in range(1, n - 1):
        # Среднее арифметическое трёх соседних точек
        smoothed[i] = (y_points[i - 1] + y_points[i] + y_points[i + 1]) / 3.0

    # Последняя точка остаётся без изменений
    smoothed[n - 1] = y_points[n - 1]

    return smoothed


def smooth_3points_weighted(y_points, weight_center=0.5):
    """
    Взвешенное сглаживание по 3 точкам

    y_smoothed[i] = w*y[i] + (1-w)/2*(y[i-1] + y[i+1])

    где w - вес центральной точки (по умолчанию 0.5)

    Аргументы:
        y_points: список значений
        weight_center: вес центральной точки (от 0 до 1)
    """
    n = len(y_points)

    if n < 3:
        return y_points[:]

    smoothed = [0.0] * n
    weight_side = (1.0 - weight_center) / 2.0

    smoothed[0] = y_points[0]

    for i in range(1, n - 1):
        smoothed[i] = (weight_center * y_points[i] +
                       weight_side * (y_points[i - 1] + y_points[i + 1]))

    smoothed[n - 1] = y_points[n - 1]

    return smoothed


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 60)
    print("СГЛАЖИВАНИЕ ДАННЫХ ПО 3 ТОЧКАМ".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """Демонстрация: сглаживание зашумлённого синуса"""
    print("Демонстрация: сглаживание sin(x) с шумом")
    print()

    # Генерируем данные: синус с небольшим шумом
    x_points = [i * 0.3 for i in range(15)]
    y_points = [math.sin(x) + 0.1 * math.sin(10 * x) for x in x_points]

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
        n = int(input("Количество точек (минимум 3): "))
        x_points, y_points = [], []
        print("\nВведите данные:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    print("\nТип сглаживания:")
    print("1. Обычное (равные веса)")
    print("2. Взвешенное")

    smooth_type = input("Выбор (1/2): ").strip()

    if smooth_type == '2':
        weight = float(input("Вес центральной точки (0-1, по умолчанию 0.5): ") or "0.5")
        y_smoothed = smooth_3points_weighted(y_points, weight)
    else:
        y_smoothed = smooth_3points(y_points)

    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТЫ".center(60))
    print("=" * 60)
    print(f"\n{'x':>10} {'Исходное':>15} {'Сглаженное':>15}")
    print("-" * 42)

    for i in range(len(x_points)):
        print(f"{x_points[i]:10.4f} {y_points[i]:15.6f} {y_smoothed[i]:15.6f}")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
