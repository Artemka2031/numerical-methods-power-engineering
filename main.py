#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Главное меню программы для запуска различных программ по численным методам
для энергетики - 13 программ
"""

import os
import sys
import subprocess


def clear_screen():
    """Очистка экрана от предыдущих выводов"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Вывод заголовка программы"""
    print("=" * 70)
    # print("'!+ "+ / - "".center(70))
    print("Главное меню".center(70))
    print("=" * 70)
    print()


def print_menu():
    """Вывод списка доступных программ"""
    programs = [
        "1.  Одномерная интерполяция (метод Лагранжа)",
        "2.  Многомерная интерполяция (билинейная)",
        "3.  Сплайн интерполяция (кубические сплайны)",
        "4.  Сглаживание сплайнами по 3-м точкам",
        "5.  Сглаживание сплайнами по 5-м точкам",
        "6.  Сплайны с натяжением",
        "7.  Численное дифференцирование",
        "8.  Численное интегрирование",
        "9.  Решение нелинейных уравнений",
        "10. Поиск точки пересечения двух функций",
        "11. Решение систем линейных уравнений",
        "12. Интерполяция с применением полиномов Чебышёва",
        "13. Моменты инерции профилей по Чебышёву",
        "",
        "0.  Выход"
    ]

    print("Выберите программу для запуска:\n")
    for program in programs:
        print(program)
    print()


def get_program_path(choice):
    """Получить путь к выбранной программе"""
    programs_map = {
        '1': '01_одномерная_интерполяция/interpolation_1d.py',
        '2': '02_многомерная_интерполяция/interpolation_nd.py',
        '3': '03_кубические_сплайны/cubic_spline.py',
        '4': '04_сглаживание_3_точки/smoothing_3points.py',
        '5': '05_сглаживание_5_точек/smoothing_5points.py',
        '6': '06_сплайны_с_натяжением/tension_spline.py',
        '7': '07_дифференцирование/differentiation.py',
        '8': '08_интегрирование/integration.py',
        '9': '09_нелинейные_уравнения/nonlinear_eq.py',
        '10': '10_пересечение_функций/function_intersection.py',
        '11': '11_системы_уравнений/linear_system.py',
        '12': '12_полиномы_чебышева/chebyshev_interpolation.py',
        '13': '13_моменты_инерции/moment_of_inertia.py'
    }
    return programs_map.get(choice)


def run_program(program_path):
    """Запуск выбранной программы"""
    if not os.path.exists(program_path):
        print(f"\nОшибка: Файл {program_path} не найден!")
        input("\nНажмите Enter для продолжения...")
        return

    try:
        # Запускаем программу через subprocess
        print(f"\nЗапуск программы: {program_path}")
        print("-" * 70)

        # Используем текущий интерпретатор Python
        result = subprocess.run([sys.executable, program_path], check=False)

        print("-" * 70)
        if result.returncode != 0:
            print(f"\nПрограмма завершилась с ошибкой: {result.returncode}")

    except Exception as e:
        print(f"\nОшибка при запуске программы: {e}")

    input("\nНажмите Enter для возврата в главное меню...")


def main():
    """Главная функция программы"""
    while True:
        clear_screen()
        print_header()
        print_menu()

        choice = input("Введите номер программы (0 для выхода): ").strip()

        if choice == '0':
            print("\nСпасибо за использование программы!")
            print("До свидания!\n")
            break

        program_path = get_program_path(choice)

        if program_path:
            run_program(program_path)
        else:
            print("\nНеверный выбор! Пожалуйста, введите число от 0 до 13.")
            input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
        print("До свидания!\n")
        sys.exit(0)
