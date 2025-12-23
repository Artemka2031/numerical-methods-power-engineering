#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Одномерная интерполяция методом Лагранжа
Программа для построения интерполяционного полинома через заданные точки
"""

import math
import matplotlib.pyplot as plt
import os


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ (решение задачи) ===

def lagrange_basis(x, x_points, i):
    """
    Вычисление базисного полинома Лагранжа L_i(x)

    Базисный полином равен 1 в точке x_i и 0 во всех остальных узлах.
    Формула: L_i(x) = произведение[(x - x_j) / (x_i - x_j)] для всех j != i

    Аргументы:
        x: точка, в которой вычисляется значение
        x_points: список узлов интерполяции [x_0, x_1, ..., x_n]
        i: индекс базисного полинома
    """
    result = 1.0
    x_i = x_points[i]

    # Перемножаем все сомножители (x - x_j) / (x_i - x_j) для j != i
    for j in range(len(x_points)):
        if j != i:
            x_j = x_points[j]
            result *= (x - x_j) / (x_i - x_j)

    return result


def lagrange_interpolation(x, x_points, y_points):
    """
    Интерполяция методом Лагранжа

    Строим полином P(x) = сумма[y_i * L_i(x)] для i от 0 до n,
    где L_i(x) - базисные полиномы Лагранжа

    Этот полином степени не выше n проходит через все заданные точки.

    Аргументы:
        x: точка, в которой нужно вычислить значение полинома
        x_points: список координат x узлов интерполяции
        y_points: список координат y узлов интерполяции

    Возвращает:
        Значение интерполяционного полинома в точке x
    """
    if len(x_points) != len(y_points):
        raise ValueError("Количество x и y координат должно совпадать")

    if len(x_points) < 2:
        raise ValueError("Нужно минимум 2 точки для интерполяции")

    result = 0.0

    # Суммируем вклады всех базисных полиномов
    for i in range(len(x_points)):
        # Вклад i-го узла: y_i * L_i(x)
        result += y_points[i] * lagrange_basis(x, x_points, i)

    return result


def interpolate_range(x_points, y_points, x_start, x_end, num_points):
    """
    Вычисление значений интерполяционного полинома на отрезке

    Аргументы:
        x_points, y_points: узлы интерполяции
        x_start, x_end: границы отрезка
        num_points: количество точек для вычисления

    Возвращает:
        Два списка: x-координаты и соответствующие y-значения
    """
    x_values = []
    y_values = []

    # Вычисляем шаг
    if num_points <= 1:
        num_points = 2

    step = (x_end - x_start) / (num_points - 1)

    # Вычисляем значения полинома в точках
    for i in range(num_points):
        x = x_start + i * step
        y = lagrange_interpolation(x, x_points, y_points)
        x_values.append(x)
        y_values.append(y)

    return x_values, y_values


def plot_interpolation(x_points, y_points, filename='interpolation_plot.png'):
    """
    Построение и сохранение графика интерполяции

    Аргументы:
        x_points, y_points: узлы интерполяции
        filename: имя файла для сохранения графика
    """
    # Определяем диапазон для построения
    x_min = min(x_points)
    x_max = max(x_points)
    margin = (x_max - x_min) * 0.1  # Добавляем 10% отступ

    # Вычисляем значения интерполяционного полинома
    x_plot, y_plot = interpolate_range(x_points, y_points,
                                       x_min - margin, x_max + margin, 200)

    # Создаем график
    plt.figure(figsize=(10, 6))

    # Исходные точки
    plt.plot(x_points, y_points, 'ro', markersize=8, label='Исходные точки')

    # Интерполяционная кривая
    plt.plot(x_plot, y_plot, 'b-', linewidth=2, label='Полином Лагранжа')

    plt.xlabel('x', fontsize=12)
    plt.ylabel('y', fontsize=12)
    plt.title('Одномерная интерполяция методом Лагранжа', fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)

    # Сохраняем график
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(script_dir, filename)
    plt.savefig(filepath, dpi=150, bbox_inches='tight')
    plt.close()

    print(f"\n✓ График сохранён: {filepath}")

    return filepath


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    """Вывод заголовка программы"""
    print("=" * 60)
    print("ОДНОМЕРНАЯ ИНТЕРПОЛЯЦИЯ МЕТОДОМ ЛАГРАНЖА".center(60))
    print("=" * 60)
    print()


def input_points():
    """Ввод узлов интерполяции от пользователя"""
    print("Ввод узлов интерполяции")
    print("-" * 40)

    while True:
        try:
            n = int(input("Введите количество точек (минимум 2): "))
            if n >= 2:
                break
            print("Ошибка: нужно минимум 2 точки!")
        except ValueError:
            print("Ошибка: введите целое число!")

    x_points = []
    y_points = []

    print("\nВведите координаты точек:")
    for i in range(n):
        while True:
            try:
                x = float(input(f"x[{i}] = "))
                y = float(input(f"y[{i}] = "))
                x_points.append(x)
                y_points.append(y)
                break
            except ValueError:
                print("Ошибка: введите числа!")

    return x_points, y_points


def demo_mode():
    """Демонстрационный режим с предустановленными данными"""
    print("Демонстрационный пример:")
    print("Интерполяция функции f(x) = sin(x) на отрезке [0, π]")
    print()

    # Узлы интерполяции: равномерная сетка
    x_points = [0, math.pi/4, math.pi/2, 3*math.pi/4, math.pi]
    y_points = [math.sin(x) for x in x_points]

    print("Узлы интерполяции:")
    for i in range(len(x_points)):
        print(f"  ({x_points[i]:.4f}, {y_points[i]:.4f})")

    return x_points, y_points


def main():
    """Главная функция программы"""
    print_header()

    print("Выберите режим работы:")
    print("1. Ввести свои данные")
    print("2. Демонстрационный пример")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '2':
        x_points, y_points = demo_mode()
    else:
        x_points, y_points = input_points()

    # Построение и сохранение графика
    print("\nПостроение графика...")
    try:
        plot_interpolation(x_points, y_points)
    except Exception as e:
        print(f"⚠ Ошибка при построении графика: {e}")
        print("  Возможно, не установлена библиотека matplotlib.")
        print("  Установите её командой: pip install matplotlib")

    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТЫ ИНТЕРПОЛЯЦИИ".center(60))
    print("=" * 60)

    # Вычисление в произвольной точке
    while True:
        print("\nВведите точку x для интерполяции (или 'q' для выхода): ", end='')
        user_input = input().strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = lagrange_interpolation(x, x_points, y_points)
            print(f"P({x}) = {y:.6f}")
        except ValueError:
            print("Ошибка: введите число или 'q' для выхода")
        except Exception as e:
            print(f"Ошибка: {e}")

    print("\nСпасибо за использование программы!")


if __name__ == "__main__":
    main()
