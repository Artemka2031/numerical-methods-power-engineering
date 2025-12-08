#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
!3;06820=85 40==KE ?> 5 B>G:0<
>:0;L=>5 A3;06820=85 A 1>;55 H8@>:8< >:=>< 4;O ;CGH53> ?>402;5=8O HC<0
"""

import math


# === ""'!/ '!", ===

def smooth_5points(y_points):
    """
    !3;06820=85 <5B>4>< A:>;L7OI53> A@54=53> ?> 5 B>G:0<

    ;O B>G:8 i 2KG8A;O5BAO A@54=55:
    y_smoothed[i] = (y[i-2] + y[i-1] + y[i] + y[i+1] + y[i+2]) / 5

    @0=8G=K5 B>G:8 >1@010BK20NBAO A <5=LH8< >:=><

    @3C<5=BK:
        y_points: A?8A>: 7=0G5=89 4;O A3;06820=8O

    >72@0I05B:
        !?8A>: A3;065==KE 7=0G5=89
    """
    n = len(y_points)

    if n < 5:
        # ;O <0;>3> :>;8G5AB20 B>G5: 8A?>;L7C5< ?@>AB>5 A@54=55
        return y_points[:]

    smoothed = [0.0] * n

    # 5@2K5 425 B>G:8: A3;06820=85 A <5=LH8< >:=><
    smoothed[0] = y_points[0]
    smoothed[1] = (y_points[0] + y_points[1] + y_points[2]) / 3.0

    # !3;06820=85 2=CB@5==8E B>G5: ?> 5 A>A54=8<
    for i in range(2, n - 2):
        smoothed[i] = (y_points[i - 2] + y_points[i - 1] + y_points[i] +
                       y_points[i + 1] + y_points[i + 2]) / 5.0

    # >A;54=85 425 B>G:8
    smoothed[n - 2] = (y_points[n - 3] + y_points[n - 2] + y_points[n - 1]) / 3.0
    smoothed[n - 1] = y_points[n - 1]

    return smoothed


def smooth_5points_savitzky_golay(y_points):
    """
    !3;06820=85 D8;LB@>< !028F:>3>->;5O (C?@>IQ==0O 25@A8O 4;O 5 B>G5:)

    A?>;L7C5B 2725H5==>5 A@54=55 A :>MDD8F85=B0<8 [-3, 12, 17, 12, -3] / 35
    -B8 :>MDD8F85=BK ?>;CG5=K 87 <5B>40 =08<5=LH8E :204@0B>2 4;O ?>;8=><0 2-9 AB5?5=8

    @58<CI5AB2>: ;CGH5 A>E@0=O5B D>@<C ?8:>2 ?> A@02=5=8N A ?@>ABK< A@54=8<
    """
    n = len(y_points)

    if n < 5:
        return y_points[:]

    smoothed = [0.0] * n

    # >MDD8F85=BK !028F:>3>->;5O 4;O >:=0 5 8 ?>;8=><0 2-9 AB5?5=8
    coeffs = [-3, 12, 17, 12, -3]
    norm = 35.0

    # @0=8G=K5 B>G:8
    smoothed[0] = y_points[0]
    smoothed[1] = y_points[1]

    # =CB@5==85 B>G:8
    for i in range(2, n - 2):
        value = 0.0
        for j in range(5):
            value += coeffs[j] * y_points[i - 2 + j]
        smoothed[i] = value / norm

    # @0=8G=K5 B>G:8
    smoothed[n - 2] = y_points[n - 2]
    smoothed[n - 1] = y_points[n - 1]

    return smoothed


# === !,+ " $! ===

def print_header():
    print("=" * 60)
    print("! +%  5 "'".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """5<>=AB@0F8O"""
    print("5<>=AB@0F8O: A3;06820=85 70HC<;Q==>3> A83=0;0")
    print()

    # 5=5@8@C5< 40==K5 A HC<><
    x_points = [i * 0.2 for i in range(20)]
    y_points = [math.sin(x) + 0.15 * math.sin(15 * x) for x in x_points]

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
        n = int(input(">;8G5AB2> B>G5: (<8=8<C< 5): "))
        x_points, y_points = [], []
        print("\n2548B5 40==K5:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    print("\n5B>4 A3;06820=8O:")
    print("1. @>AB>5 A@54=55")
    print("2. !028F:89->;59")

    method = input("K1>@ (1/2): ").strip()

    if method == '2':
        y_smoothed = smooth_5points_savitzky_golay(y_points)
    else:
        y_smoothed = smooth_5points(y_points)

    print("\n" + "=" * 60)
    print(" #,""+".center(60))
    print("=" * 60)
    print(f"\n{'x':>10} {'AE>4=>5':>15} {'!3;065==>5':>15}")
    print("-" * 42)

    for i in range(len(x_points)):
        print(f"{x_points[i]:10.4f} {y_points[i]:15.6f} {y_smoothed[i]:15.6f}")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
