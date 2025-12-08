#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
!3;06820=85 40==KE ?> 3 B>G:0<
>:0;L=>5 A3;06820=85 A 8A?>;L7>20=85< A:>;L7OI53> >:=0 87 3 B>G5:
"""

import math


# === ""'!/ '!", ===

def smooth_3points(y_points):
    """
    !3;06820=85 40==KE <5B>4>< A:>;L7OI53> A@54=53> ?> 3 B>G:0<

    ;O :064>9 2=CB@5==59 B>G:8 i 2KG8A;O5BAO A@54=55:
    y_smoothed[i] = (y[i-1] + y[i] + y[i+1]) / 3

    @0=8G=K5 B>G:8 >AB0NBAO 157 87<5=5=89

    @3C<5=BK:
        y_points: A?8A>: 7=0G5=89 4;O A3;06820=8O

    >72@0I05B:
        !?8A>: A3;065==KE 7=0G5=89
    """
    n = len(y_points)

    if n < 3:
        return y_points[:]  # 54>AB0B>G=> B>G5: 4;O A3;06820=8O

    smoothed = [0.0] * n

    # 5@20O B>G:0 >AB0QBAO 157 87<5=5=89
    smoothed[0] = y_points[0]

    # !3;06820=85 2=CB@5==8E B>G5:
    for i in range(1, n - 1):
        # !@54=55 0@8D<5B8G5A:>5 B@QE A>A54=8E B>G5:
        smoothed[i] = (y_points[i - 1] + y_points[i] + y_points[i + 1]) / 3.0

    # >A;54=OO B>G:0 >AB0QBAO 157 87<5=5=89
    smoothed[n - 1] = y_points[n - 1]

    return smoothed


def smooth_3points_weighted(y_points, weight_center=0.5):
    """
    725H5==>5 A3;06820=85 ?> 3 B>G:0<

    y_smoothed[i] = w*y[i] + (1-w)/2*(y[i-1] + y[i+1])

    345 w - 25A F5=B@0;L=>9 B>G:8 (?> C<>;G0=8N 0.5)

    @3C<5=BK:
        y_points: A?8A>: 7=0G5=89
        weight_center: 25A F5=B@0;L=>9 B>G:8 (>B 0 4> 1)
    """
    n = len(y_points)

    if n < 3:
        return y_points[:]

    smoothed = [0.0] * n
    weight_side = (1.0 - weight_center) / 2.0

    smoothed[0] = y_points[0]

    for i in range(1, n - 1):
        smoothed[i] = (weight_center * y_points[i] +
                       weight_side * (y_points[i - 1] + y_points[i + 1]))

    smoothed[n - 1] = y_points[n - 1]

    return smoothed


# === !,+ " $! ===

def print_header():
    print("=" * 60)
    print("! +%  3 "'".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """5<>=AB@0F8O: A3;06820=85 70HC<;Q==>3> A8=CA0"""
    print("5<>=AB@0F8O: A3;06820=85 sin(x) A HC<><")
    print()

    # 5=5@8@C5< 40==K5: A8=CA A =51>;LH8< HC<><
    x_points = [i * 0.3 for i in range(15)]
    y_points = [math.sin(x) + 0.1 * math.sin(10 * x) for x in x_points]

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
        n = int(input(">;8G5AB2> B>G5: (<8=8<C< 3): "))
        x_points, y_points = [], []
        print("\n2548B5 40==K5:")
        for i in range(n):
            x = float(input(f"x[{i}] = "))
            y = float(input(f"y[{i}] = "))
            x_points.append(x)
            y_points.append(y)

    print("\n"8? A3;06820=8O:")
    print("1. 1KG=>5 (@02=K5 25A0)")
    print("2. 725H5==>5")

    smooth_type = input("K1>@ (1/2): ").strip()

    if smooth_type == '2':
        weight = float(input("5A F5=B@0;L=>9 B>G:8 (0-1, ?> C<>;G0=8N 0.5): ") or "0.5")
        y_smoothed = smooth_3points_weighted(y_points, weight)
    else:
        y_smoothed = smooth_3points(y_points)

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
