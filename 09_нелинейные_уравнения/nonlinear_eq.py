#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
 5H5=85 =5;8=59=KE C@02=5=89
5B>4 18A5:F88 (45;5=8O >B@57:0 ?>?>;0<) 4;O =0E>645=8O :>@=59
"""

import math


# === ""'!/ '!", ===

def bisection_method(f, a, b, tol=1e-6, max_iter=100):
    """
    5B>4 18A5:F88 4;O @5H5=8O C@02=5=8O f(x) = 0

    ;3>@8B<:
    1. @>25@O5<, GB> f(a) 8 f(b) 8<5NB @07=K5 7=0:8
    2. 0E>48< A5@548=C >B@57:0 c = (a + b) / 2
    3. A;8 f(c) 1;87:> : =C;N - =0945= :>@5=L
    4. =0G5 2K18@05< ?>;>28=C >B@57:0, 345 DC=:F8O <5=O5B 7=0:
    5. >2B>@O5< 4> 4>AB865=8O B@51C5<>9 B>G=>AB8

    @58<CI5AB20: 30@0=B8@>20==0O AE>48<>ABL, ?@>AB>B0
    54>AB0B:8: <54;5==0O AE>48<>ABL (;8=59=0O)

    @3C<5=BK:
        f: DC=:F8O, :>@5=L :>B>@>9 8I5<
        a, b: 3@0=8FK >B@57:0
        tol: B@51C5<0O B>G=>ABL
        max_iter: <0:A8<0;L=>5 G8A;> 8B5@0F89

    >72@0I05B:
        @81;86Q==>5 7=0G5=85 :>@=O, :>;8G5AB2> 8B5@0F89
    """
    fa = f(a)
    fb = f(b)

    # @>25@:0 CA;>28O ?@8<5=8<>AB8 <5B>40
    if fa * fb > 0:
        raise ValueError("$C=:F8O =5 <5=O5B 7=0: =0 >B@57:5 [a, b]")

    iteration = 0

    while iteration < max_iter:
        # !5@548=0 >B@57:0
        c = (a + b) / 2.0
        fc = f(c)

        # @>25@:0 =0 4>AB865=85 B>G=>AB8
        if abs(fc) < tol or abs(b - a) < tol:
            return c, iteration

        # K18@05< ?>;>28=C >B@57:0
        if fa * fc < 0:
            # >@5=L 2 ;52>9 ?>;>28=5
            b = c
            fb = fc
        else:
            # >@5=L 2 ?@02>9 ?>;>28=5
            a = c
            fa = fc

        iteration += 1

    # A;8 =5 A>H;>AL 70 max_iter 8B5@0F89
    return (a + b) / 2.0, iteration


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print(" ( +% # ".center(70))
    print("5B>4 18A5:F88".center(70))
    print("=" * 70)
    print()


def demo_functions():
    """01>@ 45<>=AB@0F8>==KE DC=:F89"""
    functions = {
        '1': {
            'name': 'x² - 2 = 0  (:>@5=L H 1.414)',
            'f': lambda x: x**2 - 2,
            'interval': (0, 2)
        },
        '2': {
            'name': 'x³ - x - 2 = 0  (:>@5=L H 1.521)',
            'f': lambda x: x**3 - x - 2,
            'interval': (1, 2)
        },
        '3': {
            'name': 'cos(x) - x = 0  (:>@5=L H 0.739)',
            'f': lambda x: math.cos(x) - x,
            'interval': (0, 1)
        },
        '4': {
            'name': 'e^x - 3x = 0  (:>@5=L H 1.512)',
            'f': lambda x: math.exp(x) - 3 * x,
            'interval': (1, 2)
        }
    }
    return functions


def demo_mode():
    """5<>=AB@0F8>==K9 @568<"""
    functions = demo_functions()

    print("K15@8B5 C@02=5=85:")
    for key, value in functions.items():
        print(f"{key}. {value['name']}")

    choice = input("\nK1>@: ").strip()

    if choice in functions:
        func_data = functions[choice]
        return func_data['f'], func_data['interval'], func_data['name']
    else:
        # > C<>;G0=8N ?5@2>5 C@02=5=85
        func_data = functions['1']
        return func_data['f'], func_data['interval'], func_data['name']


def custom_function():
    """>;L7>20B5;LA:0O DC=:F8O (?@>ABK5 20@80=BK)"""
    print(""8?K C@02=5=89:")
    print("1. >;8=><80;L=>5: ax² + bx + c = 0")
    print("2. -:A?>=5=F80;L=>5: e^x - k = 0")
    print("3. "@83>=><5B@8G5A:>5: sin(x) - k = 0")

    eq_type = input("\nK1>@ B8?0 (1/2/3): ").strip()

    if eq_type == '1':
        a = float(input(">MDD8F85=B a: "))
        b = float(input(">MDD8F85=B b: "))
        c = float(input(">MDD8F85=B c: "))
        f = lambda x: a * x**2 + b * x + c
        name = f"{a}x² + {b}x + {c} = 0"
    elif eq_type == '2':
        k = float(input(">=AB0=B0 k: "))
        f = lambda x: math.exp(x) - k
        name = f"e^x - {k} = 0"
    elif eq_type == '3':
        k = float(input(">=AB0=B0 k: "))
        f = lambda x: math.sin(x) - k
        name = f"sin(x) - {k} = 0"
    else:
        # > C<>;G0=8N
        f = lambda x: x**2 - 2
        name = "x² - 2 = 0"

    a = float(input("\n0G0;> >B@57:0 a: "))
    b = float(input(">=5F >B@57:0 b: "))

    return f, (a, b), name


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 5<>=AB@0F8>==K5 ?@8<5@K")
    print("2. >;L7>20B5;LA:0O DC=:F8O")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '1':
        f, interval, name = demo_mode()
    else:
        f, interval, name = custom_function()

    a, b = interval

    # 0@0<5B@K <5B>40
    tol = float(input("\n">G=>ABL (?> C<>;G0=8N 1e-6): ") or "1e-6")
    max_iter = int(input("0:A8<C< 8B5@0F89 (?> C<>;G0=8N 100): ") or "100")

    print("\n" + "=" * 70)
    print(" (".center(70))
    print("=" * 70)
    print(f"\n#@02=5=85: {name}")
    print(f"B@57>:: [{a}, {b}]")
    print(f"">G=>ABL: {tol}")

    try:
        root, iterations = bisection_method(f, a, b, tol, max_iter)

        print(f"\n0945==K9 :>@5=L: x H {root:.10f}")
        print(f"=0G5=85 DC=:F88: f(x) H {f(root):.10e}")
        print(f">;8G5AB2> 8B5@0F89: {iterations}")

    except ValueError as e:
        print(f"\nH81:0: {e}")
        print("@>25@LB5, GB> DC=:F8O <5=O5B 7=0: =0 >B@57:5.")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
