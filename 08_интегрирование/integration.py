#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
'8A;5==>5 8=B53@8@>20=85
KG8A;5=85 >?@545;Q==KE 8=B53@0;>2 <5B>40<8 B@0?5F89 8 !8<?A>=0
"""

import math


# === ""'!/ '!", ===

def trapezoidal_rule(x_points, y_points):
    """
    5B>4 B@0?5F89 4;O 2KG8A;5=8O 8=B53@0;0

    $>@<C;0: +f(x)dx H h/2 * [f(x€) + 2*f(x) + 2*f(x‚) + ... + 2*f(x™‹) + f(x™)]

    5><5B@8G5A:8: AC<<0 ?;>I0459 B@0?5F89 ?>4 :@82>9
    >3@5H=>ABL: O(h²)

    @3C<5=BK:
        x_points: C7;K @07185=8O
        y_points: 7=0G5=8O DC=:F88 2 C7;0E

    >72@0I05B:
        @81;86Q==>5 7=0G5=85 8=B53@0;0
    """
    n = len(x_points)

    if n < 2:
        return 0.0

    integral = 0.0

    # !C<<8@C5< ?;>I048 B@0?5F89
    for i in range(n - 1):
        h = x_points[i + 1] - x_points[i]
        # ;>I04L B@0?5F88: h * (y + y‚) / 2
        integral += h * (y_points[i] + y_points[i + 1]) / 2.0

    return integral


def simpsons_rule(x_points, y_points):
    """
    5B>4 !8<?A>=0 (?0@01>;) 4;O 2KG8A;5=8O 8=B53@0;0

    $>@<C;0 4;O @02=><5@=>9 A5B:8:
    +f(x)dx H h/3 * [f(x€) + 4*f(x) + 2*f(x‚) + 4*f(xƒ) + ... + f(x™)]

    5B>4 0??@>:A8<8@C5B DC=:F8N ?0@01>;0<8 =0 :064KE 42CE >B@57:0E
    >3@5H=>ABL: O(ht)

    "@51C5B =5GQB=>5 :>;8G5AB2> C7;>2 (GQB=>5 :>;8G5AB2> >B@57:>2)

    @3C<5=BK:
        x_points: C7;K @07185=8O
        y_points: 7=0G5=8O DC=:F88 2 C7;0E

    >72@0I05B:
        @81;86Q==>5 7=0G5=85 8=B53@0;0
    """
    n = len(x_points)

    if n < 3:
        # 54>AB0B>G=> B>G5:, 8A?>;L7C5< <5B>4 B@0?5F89
        return trapezoidal_rule(x_points, y_points)

    # @>25@O5< @02=><5@=>ABL A5B:8
    h = x_points[1] - x_points[0]
    is_uniform = all(abs((x_points[i + 1] - x_points[i]) - h) < 1e-10
                     for i in range(n - 1))

    if not is_uniform:
        # ;O =5@02=><5@=>9 A5B:8 8A?>;L7C5< :><?>78B=>5 ?@028;>
        return simpsons_composite(x_points, y_points)

    # A;8 GQB=>5 G8A;> B>G5: (=5GQB=>5 G8A;> >B@57:>2),
    # ?@8<5=O5< !8<?A>=0 4> ?@54?>A;54=59 B>G:8, ?>A;54=89 >B@57>: - B@0?5F859
    if n % 2 == 0:
        n_simpson = n - 1
    else:
        n_simpson = n

    integral = y_points[0] + y_points[n_simpson - 1]

    # !C<<8@C5< A :>MDD8F85=B0<8 4 8 2
    for i in range(1, n_simpson - 1):
        if i % 2 == 1:
            integral += 4 * y_points[i]
        else:
            integral += 2 * y_points[i]

    integral *= h / 3.0

    # A;8 >AB0;0AL 5IQ >4=0 B>G:0, 4>102;O5< B@0?5F859
    if n_simpson < n:
        integral += h * (y_points[n - 2] + y_points[n - 1]) / 2.0

    return integral


def simpsons_composite(x_points, y_points):
    """
    ><?>78B=>5 ?@028;> !8<?A>=0 4;O =5@02=><5@=>9 A5B:8
    @8<5=O5< ?@028;> !8<?A>=0 : :064>9 ?0@5 >B@57:>2
    """
    n = len(x_points)
    integral = 0.0

    i = 0
    while i < n - 2:
        # 5@Q< B@8 B>G:8
        h1 = x_points[i + 1] - x_points[i]
        h2 = x_points[i + 2] - x_points[i + 1]

        # @028;> !8<?A>=0 4;O =5@02=><5@=>9 A5B:8
        integral += (h1 + h2) / 6.0 * (y_points[i] + 4 * y_points[i + 1] + y_points[i + 2])

        i += 2

    # A;8 >AB0;0AL >4=0 B>G:0
    if i == n - 2:
        h = x_points[n - 1] - x_points[n - 2]
        integral += h * (y_points[n - 2] + y_points[n - 1]) / 2.0

    return integral


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print("'! "  ".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """5<>=AB@0F8O: 8=B53@0; sin(x) >B 0 4> À, B>G=>5 7=0G5=85 = 2"""
    print("5<>=AB@0F8O: 8=B53@0; +sin(x)dx >B 0 4> À")
    print("">G=>5 7=0G5=85: 2.0")
    print()

    n = 11
    x_points = [i * math.pi / (n - 1) for i in range(n)]
    y_points = [math.sin(x) for x in x_points]

    return x_points, y_points, 2.0


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 25AB8 A2>8 40==K5")
    print("2. 5<>=AB@0F8>==K9 ?@8<5@")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '2':
        x_points, y_points, exact_value = demo_mode()
    else:
        n = int(input(">;8G5AB2> B>G5: (<8=8<C< 2): "))
        x_points, y_points = [], []
        print("\n2548B5 40==K5:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)
        exact_value = None

    print("\n5B>4 8=B53@8@>20=8O:")
    print("1. 5B>4 B@0?5F89")
    print("2. 5B>4 !8<?A>=0 (1>;55 B>G=K9)")

    method = input("K1>@ (1/2): ").strip()

    if method == '1':
        integral = trapezoidal_rule(x_points, y_points)
        method_name = "5B>4 B@0?5F89"
    else:
        integral = simpsons_rule(x_points, y_points)
        method_name = "5B>4 !8<?A>=0"

    print("\n" + "=" * 70)
    print(" #,""".center(70))
    print("=" * 70)
    print(f"\n{method_name}")
    print(f"=B53@0; H {integral:.10f}")

    if exact_value is not None:
        error = abs(integral - exact_value)
        print(f"">G=>5 7=0G5=85: {exact_value:.10f}")
        print(f"1A>;NB=0O >H81:0: {error:.10e}")
        print(f"B=>A8B5;L=0O >H81:0: {error / exact_value * 100:.6f}%")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
