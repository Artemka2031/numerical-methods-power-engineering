#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Сглаживание данных по 5 точкам
Локальное сглаживание с более широким окном для лучшего подавления шума
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def smooth_5points(y_points):
    """
    Сглаживание методом скользящего среднего по 5 точкам

    Для точки i вычисляется среднее:
    y_smoothed[i] = (y[i-2] + y[i-1] + y[i] + y[i+1] + y[i+2]) / 5

    Граничные точки обрабатываются с меньшим окном

    Аргументы:
        y_points: список значений для сглаживания

    Возвращает:
        Список сглаженных значений
    """
    n = len(y_points)

    if n < 5:
        # Для малого количества точек используем простое среднее
        return y_points[:]

    smoothed = [0.0] * n

    # Первые две точки: сглаживание с меньшим окном
    smoothed[0] = y_points[0]
    smoothed[1] = (y_points[0] + y_points[1] + y_points[2]) / 3.0

    # Сглаживание внутренних точек по 5 соседним
    for i in range(2, n - 2):
        smoothed[i] = (y_points[i - 2] + y_points[i - 1] + y_points[i] +
                       y_points[i + 1] + y_points[i + 2]) / 5.0

    # Последние две точки
    smoothed[n - 2] = (y_points[n - 3] + y_points[n - 2] + y_points[n - 1]) / 3.0
    smoothed[n - 1] = y_points[n - 1]

    return smoothed


def smooth_5points_savitzky_golay(y_points):
    """
    Сглаживание фильтром Савицкого-Голея (упрощённая версия для 5 точек)

    Использует взвешенное среднее с коэффициентами [-3, 12, 17, 12, -3] / 35
    Эти коэффициенты получены из метода наименьших квадратов для полинома 2-й степени

    Преимущество: лучше сохраняет форму пиков по сравнению с простым средним
    """
    n = len(y_points)

    if n < 5:
        return y_points[:]

    smoothed = [0.0] * n

    # Коэффициенты Савицкого-Голея для окна 5 и полинома 2-й степени
    coeffs = [-3, 12, 17, 12, -3]
    norm = 35.0

    # Граничные точки
    smoothed[0] = y_points[0]
    smoothed[1] = y_points[1]

    # Внутренние точки
    for i in range(2, n - 2):
        value = 0.0
        for j in range(5):
            value += coeffs[j] * y_points[i - 2 + j]
        smoothed[i] = value / norm

    # Граничные точки
    smoothed[n - 2] = y_points[n - 2]
    smoothed[n - 1] = y_points[n - 1]

    return smoothed


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 60)
    print("СГЛАЖИВАНИЕ ДАННЫХ ПО 5 ТОЧКАМ".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """Демонстрация"""
    print("Демонстрация: сглаживание зашумлённого сигнала")
    print()

    # Генерируем данные с шумом
    x_points = [i * 0.2 for i in range(20)]
    y_points = [math.sin(x) + 0.15 * math.sin(15 * x) for x in x_points]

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
        n = int(input("Количество точек (минимум 5): "))
        x_points, y_points = [], []
        print("\nВведите данные:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    print("\nМетод сглаживания:")
    print("1. Простое среднее")
    print("2. Савицкий-Голей")

    method = input("Выбор (1/2): ").strip()

    if method == '2':
        y_smoothed = smooth_5points_savitzky_golay(y_points)
    else:
        y_smoothed = smooth_5points(y_points)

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
