#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
 5H5=85 A8AB5< ;8=59=KE C@02=5=89
5B>4 0CAA0 A ?@O<K< 8 >1@0B=K< E>4><
"""


# === ""'!/ '!", ===

def gauss_elimination(A, b):
    """
     5H5=85 A8AB5<K ;8=59=KE C@02=5=89 Ax = b <5B>4>< 0CAA0

    ;3>@8B<:
    1. @O<>9 E>4: ?@82545=85 <0B@8FK : 25@E=5B@5C3>;L=><C 284C
       ?CBQ< 2KG8B0=8O AB@>: A :>MDD8F85=B0<8
    2. 1@0B=K9 E>4: 2KG8A;5=85 =58725AB=KE >B ?>A;54=59 : ?5@2>9

    @3C<5=BK:
        A: <0B@8F0 :>MDD8F85=B>2 (A?8A>: A?8A:>2)
        b: 25:B>@ ?@02KE G0AB59 (A?8A>:)

    >72@0I05B:
        5:B>@ @5H5=8O x
    """
    n = len(b)

    # !>740Q< :>?88 4;O @01>BK
    A = [row[:] for row in A]
    b = b[:]

    # @O<>9 E>4 - ?@82545=85 : 25@E=5B@5C3>;L=><C 284C
    for k in range(n):
        # >8A: 3;02=>3> M;5<5=B0 (G0AB8G=K9 2K1>@)
        max_row = k
        for i in range(k + 1, n):
            if abs(A[i][k]) > abs(A[max_row][k]):
                max_row = i

        # 5@5AB0=>2:0 AB@>:
        A[k], A[max_row] = A[max_row], A[k]
        b[k], b[max_row] = b[max_row], b[k]

        # @>25@:0 =0 2K@>645==>ABL
        if abs(A[k][k]) < 1e-10:
            raise ValueError(f"0B@8F0 2K@>645=0 8;8 ?;>E> >1CA;>2;5=0 (AB@>:0 {k})")

        # A:;NG5=85 ?5@5<5==>9 x_k 87 C@02=5=89 k+1, ..., n
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]

    # 1@0B=K9 E>4 - 2KG8A;5=85 @5H5=8O
    x = [0.0] * n

    for i in range(n - 1, -1, -1):
        # x_i = (b_i - AC<<0(A_ij * x_j)) / A_ii
        sum_ax = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - sum_ax) / A[i][i]

    return x


def verify_solution(A, x, b):
    """
    @>25@:0 @5H5=8O: 2KG8A;5=85 Ax 8 A@02=5=85 A b

    >72@0I05B 25:B>@ =52O7>:
    """
    n = len(b)
    residuals = []

    for i in range(n):
        # KG8A;O5< i-N :><?>=5=BC Ax
        ax_i = sum(A[i][j] * x[j] for j in range(n))
        residual = abs(ax_i - b[i])
        residuals.append(residual)

    return residuals


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print(" ( !!" +% # ".center(70))
    print("5B>4 0CAA0".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """5<>=AB@0F8>==K9 ?@8<5@"""
    print("5<>=AB@0F8O: A8AB5<0 3x3")
    print("2x + y - z = 8")
    print("-3x - y + 2z = -11")
    print("-2x + y + 2z = -3")
    print("\n">G=>5 @5H5=85: x=2, y=3, z=-1")
    print()

    A = [
        [2, 1, -1],
        [-3, -1, 2],
        [-2, 1, 2]
    ]
    b = [8, -11, -3]

    return A, b, [2, 3, -1]


def input_system():
    """2>4 A8AB5<K >B ?>;L7>20B5;O"""
    n = int(input(" 07<5@=>ABL A8AB5<K (n): "))

    print(f"\n2548B5 :>MDD8F85=BK <0B@8FK A ({n}x{n}):")
    A = []
    for i in range(n):
        row = []
        print(f"!B@>:0 {i + 1}:")
        for j in range(n):
            a_ij = float(input(f"  A[{i + 1}][{j + 1}] = "))
            row.append(a_ij)
        A.append(row)

    print(f"\n2548B5 25:B>@ ?@02KE G0AB59 b:")
    b = []
    for i in range(n):
        b_i = float(input(f"  b[{i + 1}] = "))
        b.append(b_i)

    return A, b, None


def print_matrix(A, b):
    """@0A82K9 2K2>4 <0B@8FK A8AB5<K"""
    n = len(b)
    print("\n0B@8F0 A8AB5<K:")
    for i in range(n):
        row_str = "  ".join(f"{A[i][j]:8.3f}" for j in range(n))
        print(f"[ {row_str} ] [ x{i + 1} ]   [ {b[i]:8.3f} ]")


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 5<>=AB@0F8>==K9 ?@8<5@")
    print("2. 25AB8 A2>N A8AB5<C")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '1':
        A, b, exact = demo_mode()
    else:
        A, b, exact = input_system()

    print_matrix(A, b)

    print("\n" + "=" * 70)
    print(" (".center(70))
    print("=" * 70)

    try:
        x = gauss_elimination(A, b)

        print("\n0945==>5 @5H5=85:")
        for i, x_i in enumerate(x):
            print(f"  x{i + 1} = {x_i:.10f}")

        # @>25@:0 @5H5=8O
        residuals = verify_solution(A, x, b)

        print("\n@>25@:0 (=52O7:8 |Ax - b|):")
        for i, r in enumerate(residuals):
            print(f"  #@02=5=85 {i + 1}: {r:.10e}")

        max_residual = max(residuals)
        print(f"\n0:A8<0;L=0O =52O7:0: {max_residual:.10e}")

        if exact is not None:
            print("\n!@02=5=85 A B>G=K< @5H5=85<:")
            errors = [abs(x[i] - exact[i]) for i in range(len(x))]
            for i, err in enumerate(errors):
                print(f"  |x{i + 1} - x{i + 1}_exact| = {err:.10e}")

    except ValueError as e:
        print(f"\nH81:0: {e}")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
