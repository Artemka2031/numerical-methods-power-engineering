#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=B5@?>;OF8O ?>;8=><0<8 '51KHQ20
A?>;L7>20=85 >@B>3>=0;L=KE ?>;8=><>2 4;O <8=8<870F88 >H81:8 8=B5@?>;OF88
"""

import math


# === ""'!/ '!", ===

def chebyshev_nodes(n, a=-1, b=1):
    """
    #7;K '51KHQ20 =0 >B@57:5 [a, b]

    $>@<C;0: x_k = cos((2k+1)À/(2n)) 4;O k=0,1,...,n-1
    -B8 C7;K <8=8<878@CNB MDD5:B  C=35

    @5>1@07>20=85 =0 [a, b]: x = (a+b)/2 + (b-a)/2 * cos(...)
    """
    nodes = []
    for k in range(n):
        # #7;K '51KHQ20 =0 [-1, 1]
        theta = (2 * k + 1) * math.pi / (2 * n)
        x_cheb = math.cos(theta)

        # @5>1@07>20=85 =0 [a, b]
        x = (a + b) / 2.0 + (b - a) / 2.0 * x_cheb
        nodes.append(x)

    return nodes


def chebyshev_polynomial(n, x):
    """
    KG8A;5=85 ?>;8=><0 '51KHQ20 T_n(x) A ?><>ILN @5:C@@5=B=>3> A>>B=>H5=8O

    T_0(x) = 1
    T_1(x) = x
    T_{n+1}(x) = 2x*T_n(x) - T_{n-1}(x)

    @3C<5=BK:
        n: AB5?5=L ?>;8=><0
        x: B>G:0 2KG8A;5=8O (4>;6=0 1KBL 2 [-1, 1])

    >72@0I05B:
        =0G5=85 T_n(x)
    """
    if n == 0:
        return 1.0
    elif n == 1:
        return x

    #  5:C@@5=B=>5 2KG8A;5=85
    T_prev = 1.0  # T_0
    T_curr = x    # T_1

    for i in range(2, n + 1):
        T_next = 2 * x * T_curr - T_prev
        T_prev = T_curr
        T_curr = T_next

    return T_curr


def chebyshev_interpolation(x_nodes, y_nodes, x, a=-1, b=1):
    """
    =B5@?>;OF8O ?>;8=><0<8 '51KHQ20

    KG8A;O5< :>MDD8F85=BK @07;>65=8O ?> ?>;8=><0< '51KHQ20,
    70B5< >F5=8205< ?>;8=>< 2 B>G:5 x

    @8<5G0=85: MB> C?@>IQ==0O @50;870F8O G5@57 ?@O<>5 AC<<8@>20=85
    """
    n = len(x_nodes)

    # @5>1@07C5< x 2 [-1, 1]
    x_normalized = 2 * (x - a) / (b - a) - 1

    # A?>;L7C5< 8=B5@?>;OF8>==K9 ?>;8=>< 03@0=60 A C7;0<8 '51KHQ20
    # (1>;55 ?@>AB>9 ?>4E>4 4;O 45<>=AB@0F88)
    result = 0.0

    for i in range(n):
        # 078A=K9 ?>;8=>< 03@0=60
        L_i = 1.0
        x_i_norm = 2 * (x_nodes[i] - a) / (b - a) - 1

        for j in range(n):
            if j != i:
                x_j_norm = 2 * (x_nodes[j] - a) / (b - a) - 1
                L_i *= (x_normalized - x_j_norm) / (x_i_norm - x_j_norm)

        result += y_nodes[i] * L_i

    return result


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print("" /&/  '+(".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """5<>=AB@0F8O: 8=B5@?>;OF8O DC=:F88  C=35"""
    print("5<>=AB@0F8O: DC=:F8O  C=35 f(x) = 1/(1 + 25x²) =0 [-1, 1]")
    print("-B0 DC=:F8O ?>:07K205B MDD5:B  C=35 ?@8 @02=><5@=KE C7;0E.")
    print("#7;K '51KHQ20 <8=8<878@CNB MB>B MDD5:B.")
    print()

    n = 9
    a, b = -1, 1

    # #7;K '51KHQ20
    x_nodes = chebyshev_nodes(n, a, b)

    # $C=:F8O  C=35
    runge = lambda x: 1.0 / (1.0 + 25 * x**2)
    y_nodes = [runge(x) for x in x_nodes]

    print(f">;8G5AB2> C7;>2: {n}")
    print("\n#7;K '51KHQ20:")
    for i, (x, y) in enumerate(zip(x_nodes, y_nodes)):
        print(f"  x[{i}] = {x:7.4f},  f(x) = {y:7.4f}")

    return x_nodes, y_nodes, a, b, runge


def custom_mode():
    """>;L7>20B5;LA:89 @568<"""
    n = int(input(">;8G5AB2> C7;>2 (@5:><5=4C5BAO 7-11): "))

    a = float(input("0G0;> >B@57:0 a: "))
    b = float(input(">=5F >B@57:0 b: "))

    print("\nKG8A;ON C7;K '51KHQ20...")
    x_nodes = chebyshev_nodes(n, a, b)

    print("\n2548B5 7=0G5=8O DC=:F88 2 C7;0E '51KHQ20:")
    y_nodes = []
    for i, x in enumerate(x_nodes):
        y = float(input(f"  f({x:.4f}) = "))
        y_nodes.append(y)

    return x_nodes, y_nodes, a, b, None


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 5<>=AB@0F8>==K9 ?@8<5@ (DC=:F8O  C=35)")
    print("2. >;L7>20B5;LA:0O DC=:F8O")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '1':
        x_nodes, y_nodes, a, b, exact_func = demo_mode()
    else:
        x_nodes, y_nodes, a, b, exact_func = custom_mode()

    print("\n" + "=" * 70)
    print("+'! '".center(70))
    print("=" * 70)

    while True:
        user_input = input(f"\n2548B5 x  [{a}, {b}] (8;8 'q' 4;O 2KE>40): ").strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)

            if x < a or x > b:
                print(f"@54C?@5645=85: x 2=5 >B@57:0 [{a}, {b}]")

            y_interp = chebyshev_interpolation(x_nodes, y_nodes, x, a, b)

            print(f"P({x}) H {y_interp:.10f}")

            if exact_func:
                y_exact = exact_func(x)
                error = abs(y_interp - y_exact)
                print(f"">G=>5 7=0G5=85: {y_exact:.10f}")
                print(f"H81:0: {error:.10e}")

        except ValueError:
            print("H81:0 22>40!")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
