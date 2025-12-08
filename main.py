#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
;02=>5 <5=N 4;O 70?CA:0 :>=A>;L=KE ?@8;>65=89 ?> G8A;5==K< <5B>40<
@:5AB@0B>@ 2A5E 13 ?@>3@0<< ?@>5:B0
"""

import os
import sys
import subprocess


def clear_screen():
    """G8AB:0 M:@0=0 :>=A>;8"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """K2>4 703>;>2:0 ?@>3@0<<K"""
    print("=" * 70)
    print("'!+ "+ / - "".center(70))
    print(";02=>5 <5=N".center(70))
    print("=" * 70)
    print()


def print_menu():
    """K2>4 A?8A:0 4>ABC?=KE ?@>3@0<<"""
    programs = [
        "1.  4=><5@=0O 8=B5@?>;OF8O (<5B>4 03@0=60)",
        "2.  =>3><5@=0O 8=B5@?>;OF8O (18;8=59=0O)",
        "3.  !?;09= 8=B5@?>;OF8O (:C18G5A:85 A?;09=K)",
        "4.  !3;06820=85 A?;09=0<8 ?> 3-< B>G:0<",
        "5.  !3;06820=85 A?;09=0<8 ?> 5-< B>G:0<",
        "6.  !?;09=K A =0BO65=85<",
        "7.  '8A;5==>5 48DD5@5=F8@>20=85",
        "8.  '8A;5==>5 8=B53@8@>20=85",
        "9.   5H5=85 =5;8=59=KE C@02=5=89",
        "10. >8A: B>G:8 ?5@5A5G5=8O 42CE DC=:F89",
        "11.  5H5=85 A8AB5< ;8=59=KE C@02=5=89",
        "12. =B5@?>;OF8O A ?@8<5=5=85< ?>;8=><>2 '51KHQ20",
        "13. ><5=BK 8=5@F88 ?@>D8;59 ?> '51KHQ2C",
        "",
        "0.  KE>4"
    ]

    print("K15@8B5 ?@>3@0<<C 4;O 70?CA:0:\n")
    for program in programs:
        print(program)
    print()


def get_program_path(choice):
    """>72@0I05B ?CBL : 2K1@0==>9 ?@>3@0<<5"""
    programs_map = {
        '1': '01_>4=><5@=0O_8=B5@?>;OF8O/interpolation_1d.py',
        '2': '02_<=>3><5@=0O_8=B5@?>;OF8O/interpolation_nd.py',
        '3': '03_:C18G5A:85_A?;09=K/cubic_spline.py',
        '4': '04_A3;06820=85_3_B>G:8/smoothing_3points.py',
        '5': '05_A3;06820=85_5_B>G5:/smoothing_5points.py',
        '6': '06_A?;09=K_A_=0BO65=85</tension_spline.py',
        '7': '07_48DD5@5=F8@>20=85/differentiation.py',
        '8': '08_8=B53@8@>20=85/integration.py',
        '9': '09_=5;8=59=K5_C@02=5=8O/nonlinear_eq.py',
        '10': '10_?5@5A5G5=85_DC=:F89/function_intersection.py',
        '11': '11_A8AB5<K_C@02=5=89/linear_system.py',
        '12': '12_?>;8=><K_G51KH520/chebyshev_interpolation.py',
        '13': '13_<><5=BK_8=5@F88/moment_of_inertia.py'
    }
    return programs_map.get(choice)


def run_program(program_path):
    """0?CA: 2K1@0==>9 ?@>3@0<<K"""
    if not os.path.exists(program_path):
        print(f"\nH81:0: D09; {program_path} =5 =0945=!")
        input("\n06<8B5 Enter 4;O ?@>4>;65=8O...")
        return

    try:
        # 0?CA:05< ?@>3@0<<C G5@57 subprocess
        print(f"\n0?CA: ?@>3@0<<K: {program_path}")
        print("-" * 70)

        # A?>;L7C5< B5:CI89 8=B5@?@5B0B>@ Python
        result = subprocess.run([sys.executable, program_path], check=False)

        print("-" * 70)
        if result.returncode != 0:
            print(f"\n@>3@0<<0 7025@H8;0AL A :>4>< >H81:8: {result.returncode}")

    except Exception as e:
        print(f"\nH81:0 ?@8 70?CA:5 ?@>3@0<<K: {e}")

    input("\n06<8B5 Enter 4;O 2>72@0B0 2 3;02=>5 <5=N...")


def main():
    """;02=0O DC=:F8O ?@>3@0<<K"""
    while True:
        clear_screen()
        print_header()
        print_menu()

        choice = input("2548B5 =><5@ ?@>3@0<<K (0 4;O 2KE>40): ").strip()

        if choice == '0':
            print("\n!?0A81> 70 8A?>;L7>20=85 ?@>3@0<<K!")
            print("> A2840=8O!\n")
            break

        program_path = get_program_path(choice)

        if program_path:
            run_program(program_path)
        else:
            print("\n525@=K9 2K1>@! >60;C9AB0, 22548B5 G8A;> >B 0 4> 13.")
            input("\n06<8B5 Enter 4;O ?@>4>;65=8O...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n@>3@0<<0 ?@5@20=0 ?>;L7>20B5;5<.")
        print("> A2840=8O!\n")
        sys.exit(0)
