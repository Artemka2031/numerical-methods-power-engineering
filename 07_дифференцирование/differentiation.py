#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
'8A;5==>5 48DD5@5=F8@>20=85
KG8A;5=85 ?@>872>4=KE <5B>4>< :>=5G=KE @07=>AB59
"""

import math


# === ""'!/ '!", ===

def derivative_forward(x_points, y_points):
    """
    @020O (2?5@Q4) @07=>ABL: f'(x_i) H (f(x_{i+1}) - f(x_i)) / h

    A?>;L7C5BAO 4;O =0G0;L=KE B>G5:
    >3@5H=>ABL O(h)
    """
    n = len(x_points)
    derivatives = [0.0] * n

    for i in range(n - 1):
        h = x_points[i + 1] - x_points[i]
        derivatives[i] = (y_points[i + 1] - y_points[i]) / h

    # >A;54=OO B>G:0 - M:AB@0?>;OF8O
    derivatives[n - 1] = derivatives[n - 2]

    return derivatives


def derivative_backward(x_points, y_points):
    """
    520O (=0704) @07=>ABL: f'(x_i) H (f(x_i) - f(x_{i-1})) / h

    A?>;L7C5BAO 4;O :>=5G=KE B>G5:
    >3@5H=>ABL O(h)
    """
    n = len(x_points)
    derivatives = [0.0] * n

    # 5@20O B>G:0 - M:AB@0?>;OF8O
    derivatives[0] = 0.0

    for i in range(1, n):
        h = x_points[i] - x_points[i - 1]
        derivatives[i] = (y_points[i] - y_points[i - 1]) / h

    # KG8A;O5< 4;O ?5@2>9 B>G:8
    derivatives[0] = derivatives[1]

    return derivatives


def derivative_central(x_points, y_points):
    """
    &5=B@0;L=0O @07=>ABL: f'(x_i) H (f(x_{i+1}) - f(x_{i-1})) / (2h)

    081>;55 B>G=K9 <5B>4 4;O 2=CB@5==8E B>G5:
    >3@5H=>ABL O(h²)
    """
    n = len(x_points)
    derivatives = [0.0] * n

    # 5@20O B>G:0: ?@020O @07=>ABL
    h0 = x_points[1] - x_points[0]
    derivatives[0] = (y_points[1] - y_points[0]) / h0

    # =CB@5==85 B>G:8: F5=B@0;L=0O @07=>ABL
    for i in range(1, n - 1):
        h = (x_points[i + 1] - x_points[i - 1]) / 2.0
        derivatives[i] = (y_points[i + 1] - y_points[i - 1]) / (2.0 * h)

    # >A;54=OO B>G:0: ;520O @07=>ABL
    h_last = x_points[n - 1] - x_points[n - 2]
    derivatives[n - 1] = (y_points[n - 1] - y_points[n - 2]) / h_last

    return derivatives


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print("'! $$ & ".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """5<>=AB@0F8O: ?@>872>4=0O sin(x), :>B>@0O 4>;6=0 1KBL cos(x)"""
    print("5<>=AB@0F8O: 48DD5@5=F8@>20=85 f(x) = sin(x)")
    print("">G=0O ?@>872>4=0O: f'(x) = cos(x)")
    print()

    x_points = [i * 0.2 for i in range(16)]
    y_points = [math.sin(x) for x in x_points]

    return x_points, y_points


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 25AB8 A2>8 40==K5")
    print("2. 5<>=AB@0F8>==K9 ?@8<5@")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '2':
        x_points, y_points = demo_mode()
        exact_derivatives = [math.cos(x) for x in x_points]
    else:
        n = int(input(">;8G5AB2> B>G5: (<8=8<C< 2): "))
        x_points, y_points = [], []
        print("\n2548B5 40==K5:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)
        exact_derivatives = None

    print("\n5B>4 48DD5@5=F8@>20=8O:")
    print("1. @020O @07=>ABL")
    print("2. 520O @07=>ABL")
    print("3. &5=B@0;L=0O @07=>ABL (@5:><5=4C5BAO)")

    method = input("K1>@ (1/2/3): ").strip()

    if method == '1':
        derivatives = derivative_forward(x_points, y_points)
    elif method == '2':
        derivatives = derivative_backward(x_points, y_points)
    else:
        derivatives = derivative_central(x_points, y_points)

    print("\n" + "=" * 70)
    print(" #,""+".center(70))
    print("=" * 70)

    if exact_derivatives:
        print(f"\n{'x':>10} {'f(x)':>12} {'f\\'(x) G8A;.':>15} {'f\\'(x) B>G=.':>15} {'H81:0':>12}")
        print("-" * 68)
        for i in range(len(x_points)):
            error = abs(derivatives[i] - exact_derivatives[i])
            print(f"{x_points[i]:10.4f} {y_points[i]:12.6f} {derivatives[i]:15.6f} "
                  f"{exact_derivatives[i]:15.6f} {error:12.6e}")
    else:
        print(f"\n{'x':>10} {'f(x)':>12} {'f\\'(x)':>15}")
        print("-" * 40)
        for i in range(len(x_points)):
            print(f"{x_points[i]:10.4f} {y_points[i]:12.6f} {derivatives[i]:15.6f}")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
