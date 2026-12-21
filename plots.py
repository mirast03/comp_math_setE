import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BRACKET = ("bisection", "false_position")

with open("steps.json") as file:
    data = json.load(file)

os.makedirs("report", exist_ok=True)

for problem, methods in data.items():
    plt.figure(figsize=(7, 4.5))
    for method, steps in methods.items():
        # bracketing methods compare trial points, so their first step is at iteration 2
        first = 2 if method in BRACKET else 1
        xs = []
        ys = []
        for i, s in enumerate(steps):
            if s > 0:  # zero steps cannot be shown on a log axis
                xs.append(first + i)
                ys.append(s)
        if xs:
            plt.plot(xs, ys, marker="o", markersize=3, label=method.replace("_", " "))
    plt.yscale("log")
    plt.xlabel("iteration")
    plt.ylabel("|x_n - x_(n-1)|")
    plt.title(problem + ": step size vs iteration (Set E)")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("report/" + problem + ".png", dpi=200)
    plt.close()
