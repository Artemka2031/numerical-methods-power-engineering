#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4=><5@=0O 8=B5@?>;OF8O <5B>4>< 03@0=60
@>3@0<<0 4;O ?>AB@>5=8O 8=B5@?>;OF8>==>3> ?>;8=><0 G5@57 7040==K5 B>G:8
"""

import math


# === ""'!/ '!", (@5H5=85 7040G8) ===

def lagrange_basis(x, x_points, i):
    """
    KG8A;5=85 1078A=>3> ?>;8=><0 03@0=60 L_i(x)

    078A=K9 ?>;8=>< @025= 1 2 B>G:5 x_i 8 0 2> 2A5E >AB0;L=KE C7;0E.
    $>@<C;0: L_i(x) = ?@>872545=85[(x - x_j) / (x_i - x_j)] 4;O 2A5E j != i

    @3C<5=BK:
        x: B>G:0, 2 :>B>@>9 2KG8A;O5BAO 7=0G5=85
        x_points: A?8A>: C7;>2 8=B5@?>;OF88 [x_0, x_1, ..., x_n]
        i: 8=45:A 1078A=>3> ?>;8=><0
    """
    result = 1.0
    x_i = x_points[i]

    # 5@5<=>605< 2A5 A><=>68B5;8 (x - x_j) / (x_i - x_j) 4;O j != i
    for j in range(len(x_points)):
        if j != i:
            x_j = x_points[j]
            result *= (x - x_j) / (x_i - x_j)

    return result


def lagrange_interpolation(x, x_points, y_points):
    """
    =B5@?>;OF8O <5B>4>< 03@0=60

    !B@>8< ?>;8=>< P(x) = AC<<0[y_i * L_i(x)] 4;O i >B 0 4> n,
    345 L_i(x) - 1078A=K5 ?>;8=><K 03@0=60

    -B>B ?>;8=>< AB5?5=8 =5 2KH5 n ?@>E>48B G5@57 2A5 7040==K5 B>G:8.

    @3C<5=BK:
        x: B>G:0, 2 :>B>@>9 =C6=> 2KG8A;8BL 7=0G5=85 ?>;8=><0
        x_points: A?8A>: :>>@48=0B x C7;>2 8=B5@?>;OF88
        y_points: A?8A>: :>>@48=0B y C7;>2 8=B5@?>;OF88

    >72@0I05B:
        =0G5=85 8=B5@?>;OF8>==>3> ?>;8=><0 2 B>G:5 x
    """
    if len(x_points) != len(y_points):
        raise ValueError(">;8G5AB2> x 8 y :>>@48=0B 4>;6=> A>2?040BL")

    if len(x_points) < 2:
        raise ValueError("C6=> <8=8<C< 2 B>G:8 4;O 8=B5@?>;OF88")

    result = 0.0

    # !C<<8@C5< 2:;04K 2A5E 1078A=KE ?>;8=><>2
    for i in range(len(x_points)):
        # :;04 i-3> C7;0: y_i * L_i(x)
        result += y_points[i] * lagrange_basis(x, x_points, i)

    return result


def interpolate_range(x_points, y_points, x_start, x_end, num_points):
    """
    KG8A;5=85 7=0G5=89 8=B5@?>;OF8>==>3> ?>;8=><0 =0 >B@57:5

    @3C<5=BK:
        x_points, y_points: C7;K 8=B5@?>;OF88
        x_start, x_end: 3@0=8FK >B@57:0
        num_points: :>;8G5AB2> B>G5: 4;O 2KG8A;5=8O

    >72@0I05B:
        20 A?8A:0: x-:>>@48=0BK 8 A>>B25BAB2CNI85 y-7=0G5=8O
    """
    x_values = []
    y_values = []

    # KG8A;O5< H03
    if num_points <= 1:
        num_points = 2

    step = (x_end - x_start) / (num_points - 1)

    # KG8A;O5< 7=0G5=8O ?>;8=><0 2 B>G:0E
    for i in range(num_points):
        x = x_start + i * step
        y = lagrange_interpolation(x, x_points, y_points)
        x_values.append(x)
        y_values.append(y)

    return x_values, y_values


# === !,+ " $! ===

def print_header():
    """K2>4 703>;>2:0 ?@>3@0<<K"""
    print("=" * 60)
    print(" / " /&/ "  ".center(60))
    print("=" * 60)
    print()


def input_points():
    """2>4 C7;>2 8=B5@?>;OF88 >B ?>;L7>20B5;O"""
    print("2>4 C7;>2 8=B5@?>;OF88")
    print("-" * 40)

    while True:
        try:
            n = int(input("2548B5 :>;8G5AB2> B>G5: (<8=8<C< 2): "))
            if n >= 2:
                break
            print("H81:0: =C6=> <8=8<C< 2 B>G:8!")
        except ValueError:
            print("H81:0: 22548B5 F5;>5 G8A;>!")

    x_points = []
    y_points = []

    print("\n2548B5 :>>@48=0BK B>G5::")
    for i in range(n):
        while True:
            try:
                x = float(input(f"x[{i}] = "))
                y = float(input(f"y[{i}] = "))
                x_points.append(x)
                y_points.append(y)
                break
            except ValueError:
                print("H81:0: 22548B5 G8A;0!")

    return x_points, y_points


def demo_mode():
    """5<>=AB@0F8>==K9 @568< A ?@54CAB0=>2;5==K<8 40==K<8"""
    print("5<>=AB@0F8>==K9 ?@8<5@:")
    print("=B5@?>;OF8O DC=:F88 f(x) = sin(x) =0 >B@57:5 [0, À]")
    print()

    # #7;K 8=B5@?>;OF88: @02=><5@=0O A5B:0
    x_points = [0, math.pi/4, math.pi/2, 3*math.pi/4, math.pi]
    y_points = [math.sin(x) for x in x_points]

    print("#7;K 8=B5@?>;OF88:")
    for i in range(len(x_points)):
        print(f"  ({x_points[i]:.4f}, {y_points[i]:.4f})")

    return x_points, y_points


def main():
    """;02=0O DC=:F8O ?@>3@0<<K"""
    print_header()

    print("K15@8B5 @568< @01>BK:")
    print("1. 25AB8 A2>8 40==K5")
    print("2. 5<>=AB@0F8>==K9 ?@8<5@")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '2':
        x_points, y_points = demo_mode()
    else:
        x_points, y_points = input_points()

    print("\n" + "=" * 60)
    print(" #,""+ " /&".center(60))
    print("=" * 60)

    # KG8A;5=85 2 ?@>872>;L=>9 B>G:5
    while True:
        print("\n2548B5 B>G:C x 4;O 8=B5@?>;OF88 (8;8 'q' 4;O 2KE>40): ", end='')
        user_input = input().strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = lagrange_interpolation(x, x_points, y_points)
            print(f"P({x}) = {y:.6f}")
        except ValueError:
            print("H81:0: 22548B5 G8A;> 8;8 'q' 4;O 2KE>40")
        except Exception as e:
            print(f"H81:0: {e}")

    print("\n!?0A81> 70 8A?>;L7>20=85 ?@>3@0<<K!")


if __name__ == "__main__":
    main()
