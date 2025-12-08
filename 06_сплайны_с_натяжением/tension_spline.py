#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
!?;09=K A =0BO65=85< (Tension Splines)
>48D8:0F8O :C18G5A:8E A?;09=>2 A ?0@0<5B@>< =0BO65=8O 4;O :>=B@>;O 3;04:>AB8
"""

import math


# === ""'!/ '!", ===

def tension_spline_interpolation(x_points, y_points, x_eval, tension=0.0):
    """
    =B5@?>;OF8O A?;09=>< A =0BO65=85<

    0@0<5B@ =0BO65=8O Ä (tension) :>=B@>;8@C5B ?>2545=85 A?;09=0:
    - Ä = 0: >1KG=K9 :C18G5A:89 A?;09=
    - Ä > 0: A?;09= "=0BO38205BAO", ?@81;860OAL : ;><0=>9
    - Ä ’ : A?;09= AB0=>28BAO :CA>G=>-;8=59=K<

    #?@>IQ==0O @50;870F8O: 8A?>;L7C5< 2725H5==CN :><18=0F8N
    :C18G5A:>3> A?;09=0 8 ;8=59=>9 8=B5@?>;OF88

    @3C<5=BK:
        x_points: C7;K 8=B5@?>;OF88
        y_points: 7=0G5=8O 2 C7;0E
        x_eval: B>G:0 2KG8A;5=8O
        tension: ?0@0<5B@ =0BO65=8O (0 d Ä d 10)

    >72@0I05B:
        =0G5=85 A?;09=0 2 B>G:5 x_eval
    """
    # >@<0;87C5< ?0@0<5B@ =0BO65=8O
    tau = max(0.0, min(tension, 10.0))

    # 0E>48< 8=B5@20;
    i = find_interval(x_eval, x_points)

    if i < 0:
        i = 0
    if i >= len(x_points) - 1:
        i = len(x_points) - 2

    x0, x1 = x_points[i], x_points[i + 1]
    y0, y1 = y_points[i], y_points[i + 1]

    # >@<8@>20==>5 ?>;>65=85 2=CB@8 8=B5@20;0 [0, 1]
    t = (x_eval - x0) / (x1 - x0) if x1 != x0 else 0.0

    # 8=59=0O 8=B5@?>;OF8O
    y_linear = (1 - t) * y0 + t * y1

    # C18G5A:0O 8=B5@?>;OF8O (M@<8B>20 A >F5=:>9 ?@>872>4=KE)
    # F5=8205< ?@>872>4=K5 2 C7;0E
    m0 = estimate_derivative(x_points, y_points, i)
    m1 = estimate_derivative(x_points, y_points, i + 1)

    h = x1 - x0

    # C18G5A:89 M@<8B>2 A?;09=
    h00 = 2*t**3 - 3*t**2 + 1
    h10 = t**3 - 2*t**2 + t
    h01 = -2*t**3 + 3*t**2
    h11 = t**3 - t**2

    y_cubic = h00 * y0 + h10 * h * m0 + h01 * y1 + h11 * h * m1

    # 725H5==0O :><18=0F8O: ?@8 C25;8G5=88 =0BO65=8O 1>;LH5 25A ;8=59=>9
    weight_linear = tau / 10.0
    weight_cubic = 1.0 - weight_linear

    y_result = weight_cubic * y_cubic + weight_linear * y_linear

    return y_result


def find_interval(x, x_points):
    """>8A: 8=B5@20;0, A>45@60I53> B>G:C x"""
    for i in range(len(x_points) - 1):
        if x_points[i] <= x <= x_points[i + 1]:
            return i
    if x < x_points[0]:
        return 0
    return len(x_points) - 2


def estimate_derivative(x_points, y_points, i):
    """
    F5=:0 ?@>872>4=>9 2 C7;5 i

    A?>;L7C5< F5=B@0;L=CN @07=>ABL 4;O 2=CB@5==8E B>G5:
    8 >4=>AB>@>==85 @07=>AB8 4;O 3@0=8G=KE
    """
    n = len(x_points)

    if i == 0:
        # @020O @07=>ABL
        h = x_points[1] - x_points[0]
        return (y_points[1] - y_points[0]) / h
    elif i == n - 1:
        # 520O @07=>ABL
        h = x_points[n - 1] - x_points[n - 2]
        return (y_points[n - 1] - y_points[n - 2]) / h
    else:
        # &5=B@0;L=0O @07=>ABL
        h1 = x_points[i] - x_points[i - 1]
        h2 = x_points[i + 1] - x_points[i]
        return ((y_points[i] - y_points[i - 1]) / h1 +
                (y_points[i + 1] - y_points[i]) / h2) / 2.0


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print("!+ ! "/".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """5<>=AB@0F8O"""
    print("5<>=AB@0F8O: 8=B5@?>;OF8O DC=:F88 A >AF8;;OF8O<8")
    print("">G:8: [(0,0), (1,1), (2,-1), (3,1), (4,0)]")
    print()

    x_points = [0, 1, 2, 3, 4]
    y_points = [0, 1, -1, 1, 0]

    return x_points, y_points


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 5<>=AB@0F8>==K9 ?@8<5@")
    print("2. 25AB8 A2>8 40==K5")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '1':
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

    print("\n0@0<5B@ =0BO65=8O Ä:")
    print("  Ä = 0:  >1KG=K9 :C18G5A:89 A?;09= (3;04:89)")
    print("  Ä = 5:  A@54=OO =0BO65=85")
    print("  Ä = 10: <0:A8<0;L=>5 =0BO65=85 (?>GB8 ;><0=0O)")

    tension = float(input("\n2548B5 Ä (0-10): ") or "0")

    print("\n" + "=" * 70)
    print("+'! '".center(70))
    print("=" * 70)

    while True:
        user_input = input("\n2548B5 x (8;8 'q' 4;O 2KE>40): ").strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = tension_spline_interpolation(x_points, y_points, x, tension)
            print(f"S({x}) = {y:.6f}")
        except:
            print("H81:0 22>40!")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
