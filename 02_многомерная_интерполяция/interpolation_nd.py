#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=>3><5@=0O 8=B5@?>;OF8O (18;8=59=0O 8=B5@?>;OF8O 4;O 2D)
@>3@0<<0 4;O 8=B5@?>;OF88 7=0G5=89 =0 42C<5@=>9 @53C;O@=>9 A5B:5
"""


# === ""'!/ '!", ===

def bilinear_interpolation(x, y, grid_x, grid_y, grid_z):
    """
    8;8=59=0O 8=B5@?>;OF8O =0 @53C;O@=>9 A5B:5

    5B>4: A=0G0;0 8=B5@?>;8@C5< ?> x ?@8 D8:A8@>20==>< y,
    70B5< ?> y 4;O ?>;CG5=8O 8B>3>2>3> 7=0G5=8O.

    $>@<C;0: f(x,y) H (1-t)·[(1-s)·f00 + s·f10] + t·[(1-s)·f01 + s·f11]
    345 s = (x-x0)/(x1-x0), t = (y-y0)/(y1-y0)

    @3C<5=BK:
        x, y: :>>@48=0BK B>G:8 8=B5@?>;OF88
        grid_x: A?8A>: x-:>>@48=0B A5B:8 [x0, x1, ..., xn]
        grid_y: A?8A>: y-:>>@48=0B A5B:8 [y0, y1, ..., ym]
        grid_z: 42C<5@=K9 <0AA82 7=0G5=89 [[z00, z01, ...], [z10, z11, ...], ...]

    >72@0I05B:
        =B5@?>;8@>20==>5 7=0G5=85
    """
    # 0E>48< 8=45:AK 1;8609H8E C7;>2 A5B:8
    i = find_interval(x, grid_x)
    j = find_interval(y, grid_y)

    # @0=8G=K5 A;CG08
    if i < 0:
        i = 0
    if i >= len(grid_x) - 1:
        i = len(grid_x) - 2

    if j < 0:
        j = 0
    if j >= len(grid_y) - 1:
        j = len(grid_y) - 2

    # >>@48=0BK C3;>2 OG59:8
    x0, x1 = grid_x[i], grid_x[i + 1]
    y0, y1 = grid_y[j], grid_y[j + 1]

    # =0G5=8O 2 C3;0E
    z00 = grid_z[i][j]      # (x0, y0)
    z10 = grid_z[i + 1][j]  # (x1, y0)
    z01 = grid_z[i][j + 1]  # (x0, y1)
    z11 = grid_z[i + 1][j + 1]  # (x1, y1)

    # >@<8@>20==K5 :>>@48=0BK 2=CB@8 OG59:8 [0, 1]
    s = (x - x0) / (x1 - x0) if x1 != x0 else 0.0
    t = (y - y0) / (y1 - y0) if y1 != y0 else 0.0

    # 8;8=59=0O 8=B5@?>;OF8O
    # !=0G0;0 8=B5@?>;OF8O ?> x ?@8 y=y0 8 y=y1
    z_y0 = (1 - s) * z00 + s * z10
    z_y1 = (1 - s) * z01 + s * z11

    # 0B5< 8=B5@?>;OF8O ?> y
    z = (1 - t) * z_y0 + t * z_y1

    return z


def find_interval(value, grid):
    """
    >8A: 8=B5@20;0 2 >BA>@B8@>20==>9 A5B:5

    >72@0I05B 8=45:A i B0:>9, GB> grid[i] <= value < grid[i+1]
    """
    for i in range(len(grid) - 1):
        if grid[i] <= value < grid[i + 1]:
            return i

    # A;8 7=0G5=85 70 ?@545;0<8 A5B:8
    if value < grid[0]:
        return -1
    if value >= grid[-1]:
        return len(grid) - 1

    return 0


# === !,+ " $! ===

def print_header():
    """K2>4 703>;>2:0"""
    print("=" * 60)
    print(" / " /&/ (/)".center(60))
    print("=" * 60)
    print()


def demo_mode():
    """5<>=AB@0F8>==K9 ?@8<5@"""
    print("5<>=AB@0F8O: 8=B5@?>;OF8O DC=:F88 f(x,y) = x² + y²")
    print()

    # !5B:0 4x4
    grid_x = [0.0, 1.0, 2.0, 3.0]
    grid_y = [0.0, 1.0, 2.0, 3.0]

    # =0G5=8O DC=:F88 2 C7;0E
    grid_z = []
    for x in grid_x:
        row = []
        for y in grid_y:
            row.append(x*x + y*y)
        grid_z.append(row)

    print("!5B:0 C7;>2:")
    print(f"X: {grid_x}")
    print(f"Y: {grid_y}")
    print("\n=0G5=8O 2 C7;0E:")
    for i, x in enumerate(grid_x):
        print(f"x={x}: {grid_z[i]}")

    return grid_x, grid_y, grid_z


def input_grid():
    """2>4 A5B:8 >B ?>;L7>20B5;O"""
    print("2>4 ?0@0<5B@>2 A5B:8")
    print("-" * 40)

    while True:
        try:
            nx = int(input(">;8G5AB2> C7;>2 ?> X (<8=8<C< 2): "))
            ny = int(input(">;8G5AB2> C7;>2 ?> Y (<8=8<C< 2): "))
            if nx >= 2 and ny >= 2:
                break
            print("H81:0: =C6=> <8=8<C< 2 C7;0 ?> :064>9 >A8!")
        except ValueError:
            print("H81:0: 22548B5 F5;K5 G8A;0!")

    print("\n2548B5 :>>@48=0BK C7;>2 ?> X:")
    grid_x = []
    for i in range(nx):
        while True:
            try:
                x = float(input(f"x[{i}] = "))
                grid_x.append(x)
                break
            except ValueError:
                print("H81:0: 22548B5 G8A;>!")

    print("\n2548B5 :>>@48=0BK C7;>2 ?> Y:")
    grid_y = []
    for i in range(ny):
        while True:
            try:
                y = float(input(f"y[{i}] = "))
                grid_y.append(y)
                break
            except ValueError:
                print("H81:0: 22548B5 G8A;>!")

    print("\n2548B5 7=0G5=8O 2 C7;0E A5B:8:")
    grid_z = []
    for i in range(nx):
        row = []
        for j in range(ny):
            while True:
                try:
                    z = float(input(f"z[{i}][{j}] (x={grid_x[i]}, y={grid_y[j]}) = "))
                    row.append(z)
                    break
                except ValueError:
                    print("H81:0: 22548B5 G8A;>!")
        grid_z.append(row)

    return grid_x, grid_y, grid_z


def main():
    """;02=0O DC=:F8O"""
    print_header()

    print("K15@8B5 @568<:")
    print("1. 25AB8 A2>8 40==K5")
    print("2. 5<>=AB@0F8>==K9 ?@8<5@")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '2':
        grid_x, grid_y, grid_z = demo_mode()
    else:
        grid_x, grid_y, grid_z = input_grid()

    print("\n" + "=" * 60)
    print("" /&/ '".center(60))
    print("=" * 60)

    while True:
        print("\n2548B5 :>>@48=0BK 4;O 8=B5@?>;OF88 (8;8 'q' 4;O 2KE>40):")
        user_input = input("x = ").strip()

        if user_input.lower() == 'q':
            break

        try:
            x = float(user_input)
            y = float(input("y = "))

            z = bilinear_interpolation(x, y, grid_x, grid_y, grid_z)
            print(f"\nf({x}, {y}) H {z:.6f}")

        except ValueError:
            print("H81:0: 22548B5 G8A;0!")
        except Exception as e:
            print(f"H81:0: {e}")

    print("\n!?0A81> 70 8A?>;L7>20=85 ?@>3@0<<K!")


if __name__ == "__main__":
    main()
