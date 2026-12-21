import math


def _diverged(x):
    return not math.isfinite(x) or abs(x) > 1e12


def _result(f, x, steps, status):
    last_step = steps[-1] if steps else None
    try:
        residual = abs(f(x))
    except OverflowError:
        residual = float("inf")
    except (ZeroDivisionError, ValueError):
        residual = float("nan")
    return x, len(steps), last_step, residual, status, steps


def fixed_point(f, g, x0, tol=1e-9, max_iter=200):
    x = x0
    steps = []

    try:
        if f(x) == 0:
            return _result(f, x, steps, "converged")

        for _ in range(max_iter):
            x_new = g(x)  # x_{n+1} = g(x_n)
            steps.append(abs(x_new - x))
            x = x_new

            if _diverged(x):
                return _result(f, x, steps, "diverged")
            if f(x) == 0 or steps[-1] < tol:
                return _result(f, x, steps, "converged")

    except ZeroDivisionError:
        return _result(f, x, steps, "failed")
    except OverflowError:
        return _result(f, x, steps, "diverged")

    return _result(f, x, steps, "max_iter")


def secant(f, a, b, tol=1e-9, max_iter=200):
    x0 = a
    x1 = b
    steps = []

    try:
        for x in (x0, x1):
            if f(x) == 0:
                return _result(f, x, steps, "converged")

        for _ in range(max_iter):
            # x_{n+1} = x_n - f(x_n) * (x_n - x_{n-1}) / (f(x_n) - f(x_{n-1}))
            x_new = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
            steps.append(abs(x_new - x1))
            x0, x1 = x1, x_new

            if _diverged(x1):
                return _result(f, x1, steps, "diverged")
            if f(x1) == 0 or steps[-1] < tol:
                return _result(f, x1, steps, "converged")

    except ZeroDivisionError:
        return _result(f, x1, steps, "failed")
    except OverflowError:
        return _result(f, x1, steps, "diverged")

    return _result(f, x1, steps, "max_iter")
