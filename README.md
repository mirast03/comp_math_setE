# Assignment 1: Finding Roots Numerically (Set E)

Computational Mathematics · Team 6 · Research pair T6 (Newton–Raphson and Müller)
Members: Miras, Aslan, Beimzhan

## Files
- `problems.py` – P1–P4: functions, derivatives, g(x), intervals, starting values
- `methods_bracket.py` – bisection, false position
- `methods_open.py` – fixed-point iteration, secant
- `methods_newton.py` – Newton–Raphson, Müller (complex arithmetic)
- `main.py` – runs all 25 runs, writes `results.csv` and `steps.json`
- `plots.py` – step size vs iteration plots (`report/P1–P4.png`)
- `report/` – report and slides (PDF)

## How to run
pip install scipy matplotlib
python main.py
python plots.py

Tolerance 1e-9, max 200 updates. scipy.optimize.brentq is used only to check the roots.
