import math
def f1(x):
    return x ** 3 - 7 * x ** 2 + 20 * x - 24

def df1(x):
    return 3 * x ** 2 - 14 * x + 20

def g1(x):
    return x - f1(x) / 5

def f2(x):
    return math.exp(-x) - 5 * x

def df2(x):
    return -math.exp(-x) - 5

def g2(x):
    return math.exp(-x) / 5

def f3(x):
    return (x - 5) ** 3

def df3(x):
    return 3 * (x - 5) ** 2

def g3(x):
    return x - f3(x)

def f4(x):
    return math.atan(x - 2)

def df4(x):
    return 1 / (1 + (x - 2) ** 2)

def g4(x):
    return x - math.atan(x - 2)

PROBLEMS = {
    "P1": {"f": f1, "df": df1, "g": g1, "a": 1.5, "b": 5, "x0": 4.2},
    "P2": {"f": f2, "df": df2, "g": g2, "a": 0, "b": 1, "x0": 0.5},
    "P3": {"f": f3, "df": df3, "g": g3, "a": 4, "b": 6.5, "x0": 6.5},
    "P4": {"f": f4, "df": df4, "g": g4, "a": -2, "b": 8, "x0": 0},
}

MULLER_EXTRA_P1 = (4, 5, 6)
