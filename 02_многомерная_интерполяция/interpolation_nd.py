#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Многомерная интерполяция (билинейная интерполяция для 2D)
Программа для интерполяции значений на двумерной регулярной сетке
"""

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import os


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def bilinear_interpolation(x, y, grid_x, grid_y, grid_z):
    """
    Билинейная интерполяция на регулярной сетке

    Метод: сначала интерполируем по x при фиксированном y,
    затем по y для получения итогового значения.

    Формула: f(x,y) ≈ (1-t)·[(1-s)·f00 + s·f10] + t·[(1-s)·f01 + s·f11]
    где s = (x-x0)/(x1-x0), t = (y-y0)/(y1-y0)

    Аргументы:
        x, y: координаты точки интерполяции
        grid_x: список x-координат сетки [x0, x1, ..., xn]
        grid_y: список y-координат сетки [y0, y1, ..., ym]
        grid_z: двумерный массив значений [[z00, z01, ...], [z10, z11, ...], ...]

    Возвращает:
        Интерполированное значение
    """
    # Находим индексы ближайших узлов сетки
    i = find_interval(x, grid_x)
    j = find_interval(y, grid_y)

    # Граничные случаи
    if i < 0:
        i = 0
    if i >= len(grid_x) - 1:
        i = len(grid_x) - 2

    if j < 0:
        j = 0
    if j >= len(grid_y) - 1:
        j = len(grid_y) - 2

    # Координаты углов ячейки
    x0, x1 = grid_x[i], grid_x[i + 1]
    y0, y1 = grid_y[j], grid_y[j + 1]

    # Значения в углах
    z00 = grid_z[i][j]      # (x0, y0)
    z10 = grid_z[i + 1][j]  # (x1, y0)
    z01 = grid_z[i][j + 1]  # (x0, y1)
    z11 = grid_z[i + 1][j + 1]  # (x1, y1)

    # Нормированные координаты внутри ячейки [0, 1]
    s = (x - x0) / (x1 - x0) if x1 != x0 else 0.0
    t = (y - y0) / (y1 - y0) if y1 != y0 else 0.0

    # Билинейная интерполяция
    # Сначала интерполяция по x при y=y0 и y=y1
    z_y0 = (1 - s) * z00 + s * z10
    z_y1 = (1 - s) * z01 + s * z11

    # Затем интерполяция по y
    z = (1 - t) * z_y0 + t * z_y1

    return z


def find_interval(value, grid):
    """
    Поиск интервала в отсортированной сетке

    Возвращает индекс i такой, что grid[i] <= value < grid[i+1]
    """
    for i in range(len(grid) - 1):
        if grid[i] <= value < grid[i + 1]:
            return i

    # Если значение за пределами сетки
    if value < grid[0]:
        return -1
    if value >= grid[-1]:
        return len(grid) - 1

    return 0


def plot_bilinear_interpolation(grid_x, grid_y, grid_z, filename='interpolation_2d_plot.png'):
    """
    Построение 3D графика билинейной интерполяции

    Аргументы:
        grid_x, grid_y: координаты узлов сетки
        grid_z: значения в узлах
        filename: имя файла для сохранения
    """
    # Создаём плотную сетку для интерполяции
    x_min, x_max = min(grid_x), max(grid_x)
    y_min, y_max = min(grid_y), max(grid_y)

    x_dense = np.linspace(x_min, x_max, 50)
    y_dense = np.linspace(y_min, y_max, 50)
    X, Y = np.meshgrid(x_dense, y_dense)

    # Вычисляем интерполированные значения
    Z = np.zeros_like(X)
    for i in range(len(x_dense)):
        for j in range(len(y_dense)):
            Z[j, i] = bilinear_interpolation(x_dense[i], y_dense[j],
                                            grid_x, grid_y, grid_z)

    # Создаём 3D график
    fig = plt.figure(figsize=(12, 5))

    # 3D поверхность
    ax1 = fig.add_subplot(121, projection='3d')
    surf = ax1.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8, edgecolor='none')

    # Исходные точки сетки
    X_grid, Y_grid = np.meshgrid(grid_x, grid_y)
    Z_grid = np.array(grid_z).T  # Транспонируем для правильной индексации
    ax1.scatter(X_grid, Y_grid, Z_grid, color='red', s=50, label='Узлы сетки')

    ax1.set_xlabel('X', fontsize=10)
    ax1.set_ylabel('Y', fontsize=10)
    ax1.set_zlabel('Z', fontsize=10)
    ax1.set_title('3D поверхность', fontsize=12, fontweight='bold')
    ax1.legend()
    fig.colorbar(surf, ax=ax1, shrink=0.5)

    # Контурный график
    ax2 = fig.add_subplot(122)
    contour = ax2.contourf(X, Y, Z, levels=20, cmap='viridis')
    ax2.scatter(X_grid, Y_grid, color='red', s=50, zorder=5, label='Узлы сетки')
    ax2.set_xlabel('X', fontsize=10)
    ax2.set_ylabel('Y', fontsize=10)
    ax2.set_title('Контурный график', fontsize=12, fontweight='bold')
    ax2.legend()
    fig.colorbar(contour, ax=ax2)

    plt.tight_layout()

    # Сохраняем график
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(script_dir, filename)
    plt.savefig(filepath, dpi=150, bbox_inches='tight')
    plt.close()

    print(f"\n✓ График сохранён: {filepath}")

    return filepath


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    """Вывод заголовка"""
    print("=" * 60)
    print("МНОГОМЕРНАЯ ИНТЕРПОЛЯЦИЯ (БИЛИНЕЙНАЯ)".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """Демонстрационный пример"""
    print("Демонстрация: интерполяция функции f(x,y) = x² + y²")
    print()

    # Сетка 4x4
    grid_x = [0.0, 1.0, 2.0, 3.0]
    grid_y = [0.0, 1.0, 2.0, 3.0]

    # Значения функции в узлах
    grid_z = []
    for x in grid_x:
        row = []
        for y in grid_y:
            row.append(x*x + y*y)
        grid_z.append(row)

    print("Сетка узлов:")
    print(f"X: {grid_x}")
    print(f"Y: {grid_y}")
    print("\nЗначения в узлах:")
    for i, x in enumerate(grid_x):
        print(f"x={x}: {grid_z[i]}")

    return grid_x, grid_y, grid_z


def input_grid():
    """Ввод сетки от пользователя"""
    print("Ввод параметров сетки")
    print("-" * 40)

    while True:
        try:
            nx = int(input("Количество узлов по X (минимум 2): "))
            ny = int(input("Количество узлов по Y (минимум 2): "))
            if nx >= 2 and ny >= 2:
                break
            print("Ошибка: нужно минимум 2 узла по каждой оси!")
        except ValueError:
            print("Ошибка: введите целые числа!")

    print("\nВведите координаты узлов по X:")
    grid_x = []
    for i in range(nx):
        while True:
            try:
                x = float(input(f"x[{i}] = "))
                grid_x.append(x)
                break
            except ValueError:
                print("Ошибка: введите число!")

    print("\nВведите координаты узлов по Y:")
    grid_y = []
    for i in range(ny):
        while True:
            try:
                y = float(input(f"y[{i}] = "))
                grid_y.append(y)
                break
            except ValueError:
                print("Ошибка: введите число!")

    print("\nВведите значения в узлах сетки:")
    grid_z = []
    for i in range(nx):
        row = []
        for j in range(ny):
            while True:
                try:
                    z = float(input(f"z[{i}][{j}] (x={grid_x[i]}, y={grid_y[j]}) = "))
                    row.append(z)
                    break
                except ValueError:
                    print("Ошибка: введите число!")
        grid_z.append(row)

    return grid_x, grid_y, grid_z


def main():
    """Главная функция"""
    print_header()

    print("Выберите режим:")
    print("1. Ввести свои данные")
    print("2. Демонстрационный пример")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '2':
        grid_x, grid_y, grid_z = demo_mode()
    else:
        grid_x, grid_y, grid_z = input_grid()

    # Построение и сохранение графика
    print("\nПостроение графика...")
    try:
        plot_bilinear_interpolation(grid_x, grid_y, grid_z)
    except Exception as e:
        print(f"⚠ Ошибка при построении графика: {e}")
        print("  Возможно, не установлены библиотеки matplotlib или numpy.")
        print("  Установите их командами:")
        print("    pip install matplotlib")
        print("    pip install numpy")

    print("\n" + "=" * 60)
    print("ИНТЕРПОЛЯЦИЯ ЗНАЧЕНИЙ".center(60))
    print("=" * 60)

    while True:
        print("\nВведите координаты для интерполяции (или 'q' для выхода):")
        user_input = input("x = ").strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = float(input("y = "))

            z = bilinear_interpolation(x, y, grid_x, grid_y, grid_z)
            print(f"\nf({x}, {y}) ≈ {z:.6f}")

        except ValueError:
            print("Ошибка: введите числа!")
        except Exception as e:
            print(f"Ошибка: {e}")

    print("\nСпасибо за использование программы!")


if __name__ == "__main__":
    main()
