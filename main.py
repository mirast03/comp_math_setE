import csv
import json

from scipy.optimize import brentq

from problems import PROBLEMS, MULLER_EXTRA_P1
from methods_bracket import bisection, false_position
from methods_open import fixed_point, secant
from methods_newton import newton, muller

rows = []
all_steps = {}

for name, p in PROBLEMS.items():
    f = p["f"]
    a = p["a"]
    b = p["b"]
    x0 = p["x0"]
    mid = (a + b) / 2

    results = {
        "bisection": bisection(f, a, b),
        "false_position": false_position(f, a, b),
        "fixed_point": fixed_point(f, p["g"], x0),
        "secant": secant(f, a, b),
        "newton": newton(f, p["df"], x0),
        "muller": muller(f, a, mid, b),
    }

    if name == "P1":
        results["muller_extra"] = muller(f, *MULLER_EXTRA_P1)

    scipy_root = brentq(f, a, b, maxiter=500)

    all_steps[name] = {}
    for method, result in results.items():
        root, iterations, last_step, residual, status, steps = result

        if root is None:
            error = None
        else:
            error = abs(root - scipy_root)

        rows.append([name, method, root, iterations, last_step,
                     residual, status, scipy_root, error])
        all_steps[name][method] = [float(s) for s in steps]

        print(name, method, status, iterations, root)

with open("results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["problem", "method", "root", "iterations", "last_step",
                     "residual", "status", "scipy_root", "error"])
    writer.writerows(rows)

with open("steps.json", "w") as file:
    json.dump(all_steps, file)

print("Всего запусков:", len(rows))