#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Решение нелинейных уравнений
Метод бисекции (деления отрезка пополам) для нахождения корней
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def bisection_method(f, a, b, tol=1e-6, max_iter=100):
    """
    Метод бисекции для решения уравнения f(x) = 0

    Алгоритм:
    1. Проверяем, что f(a) и f(b) имеют разные знаки
    2. Находим середину отрезка c = (a + b) / 2
    3. Если f(c) близко к нулю - найден корень
    4. Иначе выбираем половину отрезка, где функция меняет знак
    5. Повторяем до достижения требуемой точности

    Преимущества: гарантированная сходимость, простота
    Недостатки: медленная сходимость (линейная)

    Аргументы:
        f: функция, корень которой ищем
        a, b: границы отрезка
        tol: требуемая точность
        max_iter: максимальное число итераций

    Возвращает:
        Приближённое значение корня, количество итераций
    """
    fa = f(a)
    fb = f(b)

    # Проверка условия применимости метода
    if fa * fb > 0:
        raise ValueError("Функция не меняет знак на отрезке [a, b]")

    iteration = 0

    while iteration < max_iter:
        # Середина отрезка
        c = (a + b) / 2.0
        fc = f(c)

        # Проверка на достижение точности
        if abs(fc) < tol or abs(b - a) < tol:
            return c, iteration

        # Выбираем половину отрезка
        if fa * fc < 0:
            # Корень в левой половине
            b = c
            fb = fc
        else:
            # Корень в правой половине
            a = c
            fa = fc

        iteration += 1

    # Если не сошлось за max_iter итераций
    return (a + b) / 2.0, iteration


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 70)
    print("РЕШЕНИЕ НЕЛИНЕЙНЫХ УРАВНЕНИЙ".center(70))
    print("Метод бисекции".center(70))
    print("=" * 70)
    print()


def demo_functions():
    """Набор демонстрационных функций"""
    functions = {
        '1': {
            'name': 'x² - 2 = 0  (корень ≈ 1.414)',
            'f': lambda x: x**2 - 2,
            'interval': (0, 2)
        },
        '2': {
            'name': 'x³ - x - 2 = 0  (корень ≈ 1.521)',
            'f': lambda x: x**3 - x - 2,
            'interval': (1, 2)
        },
        '3': {
            'name': 'cos(x) - x = 0  (корень ≈ 0.739)',
            'f': lambda x: math.cos(x) - x,
            'interval': (0, 1)
        },
        '4': {
            'name': 'e^x - 3x = 0  (корень ≈ 1.512)',
            'f': lambda x: math.exp(x) - 3 * x,
            'interval': (1, 2)
        }
    }
    return functions


def demo_mode():
    """Демонстрационный режим"""
    functions = demo_functions()

    print("Выберите уравнение:")
    for key, value in functions.items():
        print(f"{key}. {value['name']}")

    choice = input("\nВыбор: ").strip()

    if choice in functions:
        func_data = functions[choice]
        return func_data['f'], func_data['interval'], func_data['name']
    else:
        # По умолчанию первое уравнение
        func_data = functions['1']
        return func_data['f'], func_data['interval'], func_data['name']


def custom_function():
    """Пользовательская функция (простые варианты)"""
    print("Типы уравнений:")
    print("1. Полиномиальное: ax² + bx + c = 0")
    print("2. Экспоненциальное: e^x - k = 0")
    print("3. Тригонометрическое: sin(x) - k = 0")

    eq_type = input("\nВыбор типа (1/2/3): ").strip()

    if eq_type == '1':
        a = float(input("Коэффициент a: "))
        b = float(input("Коэффициент b: "))
        c = float(input("Коэффициент c: "))
        f = lambda x: a * x**2 + b * x + c
        name = f"{a}x² + {b}x + {c} = 0"
    elif eq_type == '2':
        k = float(input("Константа k: "))
        f = lambda x: math.exp(x) - k
        name = f"e^x - {k} = 0"
    elif eq_type == '3':
        k = float(input("Константа k: "))
        f = lambda x: math.sin(x) - k
        name = f"sin(x) - {k} = 0"
    else:
        # По умолчанию
        f = lambda x: x**2 - 2
        name = "x² - 2 = 0"

    a = float(input("\nНачало отрезка a: "))
    b = float(input("Конец отрезка b: "))

    return f, (a, b), name


def main():
    print_header()

    print("Выберите режим:")
    print("1. Демонстрационные примеры")
    print("2. Пользовательская функция")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '1':
        f, interval, name = demo_mode()
    else:
        f, interval, name = custom_function()

    a, b = interval

    # Параметры метода
    tol = float(input("\nТочность (по умолчанию 1e-6): ") or "1e-6")
    max_iter = int(input("Максимум итераций (по умолчанию 100): ") or "100")

    print("\n" + "=" * 70)
    print("РЕШЕНИЕ".center(70))
    print("=" * 70)
    print(f"\nУравнение: {name}")
    print(f"Отрезок: [{a}, {b}]")
    print(f"Точность: {tol}")

    try:
        root, iterations = bisection_method(f, a, b, tol, max_iter)

        print(f"\nНайденный корень: x ≈ {root:.10f}")
        print(f"Значение функции: f(x) ≈ {f(root):.10e}")
        print(f"Количество итераций: {iterations}")

    except ValueError as e:
        print(f"\nОшибка: {e}")
        print("Проверьте, что функция меняет знак на отрезке.")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
