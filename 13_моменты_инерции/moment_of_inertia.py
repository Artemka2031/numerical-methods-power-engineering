#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KG8A;5=85 <><5=B>2 8=5@F88 ?@>D8;59 A 8A?>;L7>20=85< ?>;8=><>2 '51KHQ20
??@>:A8<0F8O :>=BC@0 ?@>D8;O 8 G8A;5==>5 8=B53@8@>20=85
"""

import math


# === ""'!/ '!", ===

def chebyshev_nodes(n, a, b):
    """#7;K '51KHQ20 =0 >B@57:5 [a, b]"""
    nodes = []
    for k in range(n):
        theta = (2 * k + 1) * math.pi / (2 * n)
        x_cheb = math.cos(theta)
        x = (a + b) / 2.0 + (b - a) / 2.0 * x_cheb
        nodes.append(x)
    return nodes


def fit_profile_polynomial(x_points, y_points):
    """
    ??@>:A8<0F8O ?@>D8;O ?>;8=><>< G5@57 B>G:8

    A?>;L7C5< ?@>AB>9 <5B>4: ?>;8=>< 03@0=60 4;O 0??@>:A8<0F88
    3@0=8FK ?@>D8;O
    """
    def polynomial(x):
        result = 0.0
        for i in range(len(x_points)):
            L_i = 1.0
            for j in range(len(x_points)):
                if j != i:
                    L_i *= (x - x_points[j]) / (x_points[i] - x_points[j])
            result += y_points[i] * L_i
        return result

    return polynomial


def compute_moment_of_inertia_Ix(x_points, y_points, n_integration=100):
    """
    KG8A;5=85 <><5=B0 8=5@F88 >B=>A8B5;L=> >A8 X

    $>@<C;0: Ix = ++ y² dA

    ;O ?@>D8;O, 7040==>3> DC=:F859 y(x):
    Ix H + y³(x) dx

    @3C<5=BK:
        x_points: x-:>>@48=0BK B>G5: ?@>D8;O
        y_points: y-:>>@48=0BK B>G5: ?@>D8;O
        n_integration: :>;8G5AB2> B>G5: 4;O G8A;5==>3> 8=B53@8@>20=8O

    >72@0I05B:
        @81;86Q==>5 7=0G5=85 Ix
    """
    # ??@>:A8<8@C5< ?@>D8;L ?>;8=><><
    y_func = fit_profile_polynomial(x_points, y_points)

    # @0=8FK 8=B53@8@>20=8O
    a = min(x_points)
    b = max(x_points)

    # '8A;5==>5 8=B53@8@>20=85 <5B>4>< B@0?5F89
    h = (b - a) / n_integration
    integral = 0.0

    for i in range(n_integration + 1):
        x = a + i * h
        y = y_func(x)

        # :;04 2 <><5=B 8=5@F88: y³
        if i == 0 or i == n_integration:
            weight = 0.5
        else:
            weight = 1.0

        integral += weight * y**3

    integral *= h

    return integral


def compute_moment_of_inertia_Iy(x_points, y_points, n_integration=100):
    """
    KG8A;5=85 <><5=B0 8=5@F88 >B=>A8B5;L=> >A8 Y

    $>@<C;0: Iy H + x² * y(x) dx
    """
    y_func = fit_profile_polynomial(x_points, y_points)

    a = min(x_points)
    b = max(x_points)

    h = (b - a) / n_integration
    integral = 0.0

    for i in range(n_integration + 1):
        x = a + i * h
        y = y_func(x)

        if i == 0 or i == n_integration:
            weight = 0.5
        else:
            weight = 1.0

        integral += weight * x**2 * y

    integral *= h

    return integral


def compute_polar_moment(x_points, y_points, n_integration=100):
    """
    >;O@=K9 <><5=B 8=5@F88: Ip = Ix + Iy
    """
    Ix = compute_moment_of_inertia_Ix(x_points, y_points, n_integration)
    Iy = compute_moment_of_inertia_Iy(x_points, y_points, n_integration)

    return Ix + Iy


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print(""+  &  $".center(70))
    print("! 8A?>;L7>20=85< ?>;8=><>2 '51KHQ20".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """5<>=AB@0F8O: ?@O<>C3>;L=K9 ?@>D8;L"""
    print("5<>=AB@0F8O: ?@O<>C3>;L=K9 ?@>D8;L")
    print("(8@8=0 b = 2, 2KA>B0 h = 1")
    print()

    # @O<>C3>;L=8:: >B -1 4> 1 ?> X, 2KA>B0 1
    x_points = [-1, -0.5, 0, 0.5, 1]
    y_points = [1, 1, 1, 1, 1]  # >AB>O==0O 2KA>B0

    print(""5>@5B8G5A:85 7=0G5=8O:")
    b, h = 2, 1
    Ix_exact = b * h**3 / 3  # ;O ?@O<>C3>;L=8:0 >B=>A8B5;L=> >A=>20=8O
    print(f"  Ix (B5>@.) H {Ix_exact:.6f}")

    return x_points, y_points


def custom_mode():
    """>;L7>20B5;LA:89 @568<"""
    print(""8?K ?@>D8;59:")
    print("1. 25AB8 B>G:8 2@CG=CN")
    print("2. 0@01>;8G5A:89 ?@>D8;L y = a*x² + b")

    choice = input("\nK1>@ (1/2): ").strip()

    if choice == '2':
        a = float(input(">MDD8F85=B a: "))
        b = float(input(">MDD8F85=B b: "))
        x_min = float(input("x_min: "))
        x_max = float(input("x_max: "))

        n = 7
        x_points = chebyshev_nodes(n, x_min, x_max)
        y_points = [a * x**2 + b for x in x_points]

    else:
        n = int(input("\n>;8G5AB2> B>G5: ?@>D8;O: "))
        x_points, y_points = [], []
        print("\n2548B5 :>>@48=0BK B>G5: ?@>D8;O:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    return x_points, y_points


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 5<>=AB@0F8>==K9 ?@8<5@")
    print("2. >;L7>20B5;LA:89 ?@>D8;L")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '1':
        x_points, y_points = demo_mode()
    else:
        x_points, y_points = custom_mode()

    print("\n@>D8;L (B>G:8):")
    for i, (x, y) in enumerate(zip(x_points, y_points)):
        print(f"  ({x:7.4f}, {y:7.4f})")

    print("\nKG8A;5=85 <><5=B>2 8=5@F88...")

    n_integration = int(input(">;8G5AB2> B>G5: 8=B53@8@>20=8O (100-1000): ") or "100")

    Ix = compute_moment_of_inertia_Ix(x_points, y_points, n_integration)
    Iy = compute_moment_of_inertia_Iy(x_points, y_points, n_integration)
    Ip = Ix + Iy

    print("\n" + "=" * 70)
    print(" #,""+".center(70))
    print("=" * 70)
    print(f"\n><5=B 8=5@F88 >B=>A8B5;L=> >A8 X:  Ix = {Ix:.10f}")
    print(f"><5=B 8=5@F88 >B=>A8B5;L=> >A8 Y:  Iy = {Iy:.10f}")
    print(f">;O@=K9 <><5=B 8=5@F88:            Ip = {Ip:.10f}")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
