#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Поиск точки пересечения двух функций
Решение уравнения f(x) = g(x) методом бисекции
"""

import math


# === МАТЕМАТИЧЕСКАЯ ЧАСТЬ ===

def find_intersection(f, g, a, b, tol=1e-6, max_iter=100):
    """
    Поиск точки пересечения двух функций f(x) и g(x)

    Сводится к решению уравнения f(x) - g(x) = 0 методом бисекции

    Аргументы:
        f, g: две функции
        a, b: границы отрезка поиска
        tol: требуемая точность
        max_iter: максимальное число итераций

    Возвращает:
        x: точка пересечения
        iterations: количество итераций
    """
    # Определяем разностную функцию
    h = lambda x: f(x) - g(x)

    ha = h(a)
    hb = h(b)

    # Проверка условия
    if ha * hb > 0:
        raise ValueError("Функции не пересекаются на данном отрезке или есть чётное число пересечений")

    iteration = 0

    while iteration < max_iter:
        c = (a + b) / 2.0
        hc = h(c)

        if abs(hc) < tol or abs(b - a) < tol:
            return c, iteration

        if ha * hc < 0:
            b = c
            hb = hc
        else:
            a = c
            ha = hc

        iteration += 1

    return (a + b) / 2.0, iteration


# === КОНСОЛЬНЫЙ ИНТЕРФЕЙС ===

def print_header():
    print("=" * 70)
    print("ПОИСК ТОЧКИ ПЕРЕСЕЧЕНИЯ ДВУХ ФУНКЦИЙ".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """Демонстрационные примеры"""
    examples = {
        '1': {
            'name': 'sin(x) и cos(x)',
            'f': lambda x: math.sin(x),
            'g': lambda x: math.cos(x),
            'interval': (0, math.pi/2),
            'exact': math.pi/4
        },
        '2': {
            'name': 'x² и 2x',
            'f': lambda x: x**2,
            'g': lambda x: 2*x,
            'interval': (0, 3),
            'exact': 2.0
        },
        '3': {
            'name': 'e^x и 3x',
            'f': lambda x: math.exp(x),
            'g': lambda x: 3*x,
            'interval': (0, 2),
            'exact': None
        }
    }

    print("Выберите пример:")
    for key, value in examples.items():
        print(f"{key}. {value['name']}")

    choice = input("\nВыбор: ").strip()

    if choice in examples:
        ex = examples[choice]
    else:
        ex = examples['1']

    return ex['f'], ex['g'], ex['interval'], ex['name'], ex.get('exact')


def create_simple_function(func_type, params):
    """Создание простой функции по типу и параметрам"""
    if func_type == '1':  # полином
        a, b, c = params
        return lambda x: a*x**2 + b*x + c, f"{a}x² + {b}x + {c}"
    elif func_type == '2':  # линейная
        k, b = params[0], params[1]
        return lambda x: k*x + b, f"{k}x + {b}"
    elif func_type == '3':  # экспонента
        k = params[0]
        return lambda x: math.exp(k*x), f"e^({k}x)"
    elif func_type == '4':  # синус
        k = params[0]
        return lambda x: math.sin(k*x), f"sin({k}x)"
    elif func_type == '5':  # косинус
        k = params[0]
        return lambda x: math.cos(k*x), f"cos({k}x)"
    else:
        return lambda x: x, "x"


def custom_mode():
    """Пользовательский режим"""
    print("\nТипы функций:")
    print("1. Полином: ax² + bx + c")
    print("2. Линейная: kx + b")
    print("3. Экспонента: e^(kx)")
    print("4. Синус: sin(kx)")
    print("5. Косинус: cos(kx)")

    print("\nПервая функция f(x):")
    type1 = input("Тип (1-5): ").strip()

    if type1 == '1':
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        f, f_name = create_simple_function('1', [a, b, c])
    elif type1 == '2':
        k = float(input("k = "))
        b = float(input("b = "))
        f, f_name = create_simple_function('2', [k, b])
    elif type1 in ['3', '4', '5']:
        k = float(input("k = "))
        f, f_name = create_simple_function(type1, [k])
    else:
        f, f_name = lambda x: x, "x"

    print("\nВторая функция g(x):")
    type2 = input("Тип (1-5): ").strip()

    if type2 == '1':
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        g, g_name = create_simple_function('1', [a, b, c])
    elif type2 == '2':
        k = float(input("k = "))
        b = float(input("b = "))
        g, g_name = create_simple_function('2', [k, b])
    elif type2 in ['3', '4', '5']:
        k = float(input("k = "))
        g, g_name = create_simple_function(type2, [k])
    else:
        g, g_name = lambda x: x**2, "x²"

    a = float(input("\nНачало отрезка a: "))
    b = float(input("Конец отрезка b: "))

    name = f"{f_name} = {g_name}"

    return f, g, (a, b), name, None


def main():
    print_header()

    print("Выберите режим:")
    print("1. Демонстрационные примеры")
    print("2. Пользовательские функции")

    choice = input("\nВыбор (1/2): ").strip()
    print()

    if choice == '1':
        f, g, interval, name, exact = demo_mode()
    else:
        f, g, interval, name, exact = custom_mode()

    a, b = interval

    tol = float(input("\nТочность (по умолчанию 1e-6): ") or "1e-6")

    print("\n" + "=" * 70)
    print("РЕЗУЛЬТАТ".center(70))
    print("=" * 70)
    print(f"\nУравнение: {name}")
    print(f"Отрезок поиска: [{a:.4f}, {b:.4f}]")

    try:
        x, iterations = find_intersection(f, g, a, b, tol)

        print(f"\nТочка пересечения: x ≈ {x:.10f}")
        print(f"f(x) ≈ {f(x):.10f}")
        print(f"g(x) ≈ {g(x):.10f}")
        print(f"Разность |f(x) - g(x)| ≈ {abs(f(x) - g(x)):.10e}")
        print(f"Итераций: {iterations}")

        if exact is not None:
            error = abs(x - exact)
            print(f"\nТочное значение: {exact:.10f}")
            print(f"Ошибка: {error:.10e}")

    except ValueError as e:
        print(f"\nОшибка: {e}")

    print("\nСпасибо!")


if __name__ == "__main__":
    main()
