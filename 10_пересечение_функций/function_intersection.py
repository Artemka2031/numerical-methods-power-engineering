#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
>8A: B>G:8 ?5@5A5G5=8O 42CE DC=:F89
 5H5=85 C@02=5=8O f(x) = g(x) <5B>4>< 18A5:F88
"""

import math


# === ""'!/ '!", ===

def find_intersection(f, g, a, b, tol=1e-6, max_iter=100):
    """
    >8A: B>G:8 ?5@5A5G5=8O 42CE DC=:F89 f(x) 8 g(x)

    !2>48BAO : @5H5=8N C@02=5=8O f(x) - g(x) = 0 <5B>4>< 18A5:F88

    @3C<5=BK:
        f, g: 425 DC=:F88
        a, b: 3@0=8FK >B@57:0 ?>8A:0
        tol: B@51C5<0O B>G=>ABL
        max_iter: <0:A8<0;L=>5 G8A;> 8B5@0F89

    >72@0I05B:
        x: B>G:0 ?5@5A5G5=8O
        iterations: :>;8G5AB2> 8B5@0F89
    """
    # ?@545;O5< @07=>AB=CN DC=:F8N
    h = lambda x: f(x) - g(x)

    ha = h(a)
    hb = h(b)

    # @>25@:0 CA;>28O
    if ha * hb > 0:
        raise ValueError("$C=:F88 =5 ?5@5A5:0NBAO =0 40==>< >B@57:5 8;8 5ABL GQB=>5 G8A;> ?5@5A5G5=89")

    iteration = 0

    while iteration < max_iter:
        c = (a + b) / 2.0
        hc = h(c)

        if abs(hc) < tol or abs(b - a) < tol:
            return c, iteration

        if ha * hc < 0:
            b = c
            hb = hc
        else:
            a = c
            ha = hc

        iteration += 1

    return (a + b) / 2.0, iteration


# === !,+ " $! ===

def print_header():
    print("=" * 70)
    print("! "'  !'/ #% $#&".center(70))
    print("=" * 70)
    print()


def demo_mode():
    """5<>=AB@0F8>==K5 ?@8<5@K"""
    examples = {
        '1': {
            'name': 'sin(x) 8 cos(x)',
            'f': lambda x: math.sin(x),
            'g': lambda x: math.cos(x),
            'interval': (0, math.pi/2),
            'exact': math.pi/4
        },
        '2': {
            'name': 'x² 8 2x',
            'f': lambda x: x**2,
            'g': lambda x: 2*x,
            'interval': (0, 3),
            'exact': 2.0
        },
        '3': {
            'name': 'e^x 8 3x',
            'f': lambda x: math.exp(x),
            'g': lambda x: 3*x,
            'interval': (0, 2),
            'exact': None
        }
    }

    print("K15@8B5 ?@8<5@:")
    for key, value in examples.items():
        print(f"{key}. {value['name']}")

    choice = input("\nK1>@: ").strip()

    if choice in examples:
        ex = examples[choice]
    else:
        ex = examples['1']

    return ex['f'], ex['g'], ex['interval'], ex['name'], ex.get('exact')


def create_simple_function(func_type, params):
    """!>740=85 ?@>AB>9 DC=:F88 ?> B8?C 8 ?0@0<5B@0<"""
    if func_type == '1':  # ?>;8=><
        a, b, c = params
        return lambda x: a*x**2 + b*x + c, f"{a}x² + {b}x + {c}"
    elif func_type == '2':  # ;8=59=0O
        k, b = params[0], params[1]
        return lambda x: k*x + b, f"{k}x + {b}"
    elif func_type == '3':  # M:A?>=5=B0
        k = params[0]
        return lambda x: math.exp(k*x), f"e^({k}x)"
    elif func_type == '4':  # A8=CA
        k = params[0]
        return lambda x: math.sin(k*x), f"sin({k}x)"
    elif func_type == '5':  # :>A8=CA
        k = params[0]
        return lambda x: math.cos(k*x), f"cos({k}x)"
    else:
        return lambda x: x, "x"


def custom_mode():
    """>;L7>20B5;LA:89 @568<"""
    print("\n"8?K DC=:F89:")
    print("1. >;8=><: ax² + bx + c")
    print("2. 8=59=0O: kx + b")
    print("3. -:A?>=5=B0: e^(kx)")
    print("4. !8=CA: sin(kx)")
    print("5. >A8=CA: cos(kx)")

    print("\n5@20O DC=:F8O f(x):")
    type1 = input(""8? (1-5): ").strip()

    if type1 == '1':
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        f, f_name = create_simple_function('1', [a, b, c])
    elif type1 == '2':
        k = float(input("k = "))
        b = float(input("b = "))
        f, f_name = create_simple_function('2', [k, b])
    elif type1 in ['3', '4', '5']:
        k = float(input("k = "))
        f, f_name = create_simple_function(type1, [k])
    else:
        f, f_name = lambda x: x, "x"

    print("\nB>@0O DC=:F8O g(x):")
    type2 = input(""8? (1-5): ").strip()

    if type2 == '1':
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        g, g_name = create_simple_function('1', [a, b, c])
    elif type2 == '2':
        k = float(input("k = "))
        b = float(input("b = "))
        g, g_name = create_simple_function('2', [k, b])
    elif type2 in ['3', '4', '5']:
        k = float(input("k = "))
        g, g_name = create_simple_function(type2, [k])
    else:
        g, g_name = lambda x: x**2, "x²"

    a = float(input("\n0G0;> >B@57:0 a: "))
    b = float(input(">=5F >B@57:0 b: "))

    name = f"{f_name} = {g_name}"

    return f, g, (a, b), name, None


def main():
    print_header()

    print("K15@8B5 @568<:")
    print("1. 5<>=AB@0F8>==K5 ?@8<5@K")
    print("2. >;L7>20B5;LA:85 DC=:F88")

    choice = input("\nK1>@ (1/2): ").strip()
    print()

    if choice == '1':
        f, g, interval, name, exact = demo_mode()
    else:
        f, g, interval, name, exact = custom_mode()

    a, b = interval

    tol = float(input("\n">G=>ABL (?> C<>;G0=8N 1e-6): ") or "1e-6")

    print("\n" + "=" * 70)
    print(" #,""".center(70))
    print("=" * 70)
    print(f"\n#@02=5=85: {name}")
    print(f"B@57>: ?>8A:0: [{a:.4f}, {b:.4f}]")

    try:
        x, iterations = find_intersection(f, g, a, b, tol)

        print(f"\n">G:0 ?5@5A5G5=8O: x H {x:.10f}")
        print(f"f(x) H {f(x):.10f}")
        print(f"g(x) H {g(x):.10f}")
        print(f" 07=>ABL |f(x) - g(x)| H {abs(f(x) - g(x)):.10e}")
        print(f"B5@0F89: {iterations}")

        if exact is not None:
            error = abs(x - exact)
            print(f"\n">G=>5 7=0G5=85: {exact:.10f}")
            print(f"H81:0: {error:.10e}")

    except ValueError as e:
        print(f"\nH81:0: {e}")

    print("\n!?0A81>!")


if __name__ == "__main__":
    main()
