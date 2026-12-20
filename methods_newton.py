import cmath


def _diverged(x):
    return not cmath.isfinite(x) or abs(x) > 1e12


def _result(f, x, steps, status):
    last_step = steps[-1] if steps else None
    try:
        residual = abs(f(x))
    except OverflowError:
        residual = float("inf")
    except (ZeroDivisionError, ValueError):
        residual = float("nan")
    return x, len(steps), last_step, residual, status, steps


def newton(f, df, x0, tol=1e-9, max_iter=200):
    x = x0
    steps = []

    try:
        if _diverged(x):
            return _result(f, x, steps, "diverged")
        if f(x) == 0:
            return _result(f, x, steps, "converged")

        for _ in range(max_iter):
            x_new = x - f(x) / df(x)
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


def muller(f, x0, x1, x2, tol=1e-9, max_iter=200):
    steps = []

    try:
        for x in (x0, x1, x2):
            if _diverged(x):
                return _result(f, x, steps, "diverged")
            if f(x) == 0:
                return _result(f, x, steps, "converged")

        for _ in range(max_iter):
            h1 = x1 - x0
            h2 = x2 - x1
            d1 = (f(x1) - f(x0)) / h1
            d2 = (f(x2) - f(x1)) / h2

            a = (d2 - d1) / (h1 + h2)
            b = d2 + a * h2
            c = f(x2)

            d = cmath.sqrt(b**2 - 4 * a * c)
            denominator = b + d if abs(b + d) >= abs(b - d) else b - d
            x_new = x2 - 2 * c / denominator

            if x_new.imag == 0:
                x_new = x_new.real

            steps.append(abs(x_new - x2))
            x0, x1, x2 = x1, x2, x_new

            if _diverged(x2):
                return _result(f, x2, steps, "diverged")
            if f(x2) == 0 or steps[-1] < tol:
                return _result(f, x2, steps, "converged")

    except ZeroDivisionError:
        return _result(f, x2, steps, "failed")
    except OverflowError:
        return _result(f, x2, steps, "diverged")

    return _result(f, x2, steps, "max_iter")
