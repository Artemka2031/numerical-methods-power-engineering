#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
C18G5A:0O A?;09=-8=B5@?>;OF8O
>AB@>5=85 3;04:>9 :@82>9 G5@57 7040==K5 B>G:8 A =5?@5@K2=>ABLN ?5@2>9 8 2B>@>9 ?@>872>4=KE
"""

import math


# === ""'!/ '!", ===

def solve_tridiagonal(a, b, c, d):
    """
     5H5=85 B@QE4803>=0;L=>9 A8AB5<K <5B>4>< ?@>3>=:8 (<5B>4 "><0A0)

    !8AB5<0 2840: a[i]*x[i-1] + b[i]*x[i] + c[i]*x[i+1] = d[i]

    @O<>9 E>4: ?@82545=85 : 25@E=5B@5C3>;L=><C 284C
    1@0B=K9 E>4: 2KG8A;5=85 @5H5=8O
    """
    n = len(d)
    c_prime = [0.0] * n
    d_prime = [0.0] * n

    # @O<>9 E>4
    c_prime[0] = c[0] / b[0]
    d_prime[0] = d[0] / b[0]

    for i in range(1, n):
        denom = b[i] - a[i] * c_prime[i - 1]
        c_prime[i] = c[i] / denom if i < n - 1 else 0
        d_prime[i] = (d[i] - a[i] * d_prime[i - 1]) / denom

    # 1@0B=K9 E>4
    x = [0.0] * n
    x[n - 1] = d_prime[n - 1]

    for i in range(n - 2, -1, -1):
        x[i] = d_prime[i] - c_prime[i] * x[i + 1]

    return x


def compute_cubic_spline_coefficients(x_points, y_points):
    """
    KG8A;5=85 :>MDD8F85=B>2 :C18G5A:>3> A?;09=0

    ;O :064>3> 8=B5@20;0 [x[i], x[i+1]] A?;09= 8<55B 284:
    S_i(x) = a_i + b_i*(x-x_i) + c_i*(x-x_i)² + d_i*(x-x_i)³

    #A;>28O:
    - !?;09= ?@>E>48B G5@57 2A5 B>G:8
    - 5?@5@K2=>ABL ?5@2>9 ?@>872>4=>9
    - 5?@5@K2=>ABL 2B>@>9 ?@>872>4=>9
    - @0=8G=K5 CA;>28O: 5AB5AB25==K9 A?;09= (2B>@0O ?@>872>4=0O =0 :>=F0E = 0)

    >72@0I05B: A?8A:8 :>MDD8F85=B>2 a, b, c, d
    """
    n = len(x_points) - 1

    # >MDD8F85=BK a - MB> ?@>AB> 7=0G5=8O 2 C7;0E
    a = y_points[:]

    # (038 <564C C7;0<8
    h = [x_points[i + 1] - x_points[i] for i in range(n)]

    # !>AB02;O5< A8AB5<C 4;O =0E>645=8O 2B>@KE ?@>872>4=KE (:>MDD8F85=B>2 c)
    # A?>;L7C5< 5AB5AB25==K5 3@0=8G=K5 CA;>28O (c[0] = c[n] = 0)

    # ;O 2=CB@5==8E C7;>2 A>AB02;O5< B@QE4803>=0;L=CN A8AB5<C
    if n > 1:
        A = [h[i - 1] for i in range(1, n)]
        B = [2 * (h[i - 1] + h[i]) for i in range(1, n)]
        C = [h[i] for i in range(1, n)]
        D = [6 * ((y_points[i + 1] - y_points[i]) / h[i] -
                  (y_points[i] - y_points[i - 1]) / h[i - 1])
             for i in range(1, n)]

        #  5H05< A8AB5<C 4;O 2=CB@5==8E C7;>2
        c_inner = solve_tridiagonal(A, B, C, D)

        # >102;O5< 3@0=8G=K5 CA;>28O
        c = [0.0] + c_inner + [0.0]
    else:
        c = [0.0, 0.0]

    # KG8A;O5< :>MDD8F85=BK b 8 d
    b = []
    d = []

    for i in range(n):
        b_i = (y_points[i + 1] - y_points[i]) / h[i] - h[i] * (2 * c[i] + c[i + 1]) / 6
        d_i = (c[i + 1] - c[i]) / (6 * h[i])
        b.append(b_i)
        d.append(d_i)

    return a, b, c, d


def evaluate_cubic_spline(x, x_points, coeffs):
    """
    KG8A;5=85 7=0G5=8O :C18G5A:>3> A?;09=0 2 B>G:5 x

    @3C<5=BK:
        x: B>G:0 2KG8A;5=8O
        x_points: C7;K A?;09=0
        coeffs: :>@B56 (a, b, c, d) A :>MDD8F85=B0<8
    """
    a, b, c, d = coeffs

    # 0E>48< 8=B5@20;
    i = 0
    for j in range(len(x_points) - 1):
        if x >= x_points[j] and x <= x_points[j + 1]:
            i = j
            break
    else:
        # -:AB@0?>;OF8O
        if x < x_points[0]:
            i = 0
        else:
            i = len(x_points) - 2

    # KG8A;O5< 7=0G5=85 ?>;8=><0
    dx = x - x_points[i]
    result = a[i] + b[i] * dx + c[i] * dx**2 + d[i] * dx**3

    return result


# === !,+ " $! ===

def print_header():
    print("=" * 60)
    print("#'!/ !-" /&/".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """5<>=AB@0F8>==K9 ?@8<5@"""
    print("5<>=AB@0F8O: A?;09= 4;O DC=:F88 f(x) = sin(x)")
    print()

    x_points = [0, math.pi/4, math.pi/2, 3*math.pi/4, math.pi]
    y_points = [math.sin(x) for x in x_points]

    print("#7;K:")
    for i in range(len(x_points)):
        print(f"  ({x_points[i]:.4f}, {y_points[i]:.4f})")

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
    else:
        n = int(input(">;8G5AB2> B>G5: (<8=8<C< 2): "))
        x_points, y_points = [], []
        print("\n2548B5 B>G:8:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    print("\nKG8A;5=85 :>MDD8F85=B>2 A?;09=0...")
    coeffs = compute_cubic_spline_coefficients(x_points, y_points)

    print("\n" + "=" * 60)
    print("+'! '".center(60))
    print("=" * 60)

    while True:
        user_input = input("\n2548B5 x (8;8 'q' 4;O 2KE>40): ").strip()
        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = evaluate_cubic_spline(x, x_points, coeffs)
            print(f"S({x}) = {y:.6f}")
        except:
            print("H81:0 22>40!")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
