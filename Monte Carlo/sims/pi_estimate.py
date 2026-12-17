## Step 2: Estimate pi
# Throw darts at the unit square [0, 1] x [0, 1]. The quarter 
# circle x^2 + y^2 <= 1 has area pi/4, so the fraction of darts
# landing inside is about pi/4. Multiply by 4
import time
import numpy as np
import matplotlib.pyplot as plt
from . import make_rng

# Vectorised version
def estimate_pi(n, rng=None):
    """Estimate pi using n random points (vectorised)."""
    if rng is None:
        rng = make_rng()
    x = rng.random(n)   # n numbers in [0, 1]
    y = rng.random(n)
    inside = x**2 + y**2 <= 1   # array of True/False
    return 4 * inside.mean()    # mean of booleans = fraction of True

# Loop version
def estimate_pi_loop(n, rng=None):
    """Same estimate with a plain Python for loop"""
    if rng is None:
        rng = make_rng()
    count = 0
    for _ in range(n):
        x = rng.random()
        y = rng.random()
        if x**2 + y**2 <= 1:
            count += 1
    return 4 * count / n

# Points helper for plotting
def sample_points(n, rng=None):
    """Return x, y arrays and the boolean 'inside' mask (for plotting)."""
    if rng is None:
        rng = make_rng()
    x = rng.random(n)
    y = rng.random(n)
    return x, y, x**2 + y**2 <= 1

if __name__ == "__main__":
    n = 1000000
    for name, fn in [("vectorised", estimate_pi), ("loop", estimate_pi_loop)]:
        t0 = time.perf_counter()
        est = fn(n)
        print(f"{name:10s} pi = {est:.5f}   time = {time.perf_counter() - t0:.3f}s")


## Step 3: Convergence and error analysis
# Goal - show that the error shrinks like 1/sqrt(N)

## Step 3.1: Add a convergence function
def convergence_study(ns=(10**2, 10**3, 10**4, 10**5, 10**6), repeats=30, seed=42):
    """For each N, run estimate_pi 'repeats' times.
    
    Returns a list of (N, mean_abs_error, std_of_estimates).
    """
    rng = make_rng(seed)    # One generator shared across all runs
    results = []
    for n in ns:
        estimates = np.array([estimate_pi(n, rng) for _ in range(repeats)])
        mean_abs_error = np.abs(estimates - np.pi).mean()
        results.append((n, mean_abs_error, estimates.std()))
    return results

## Print a table
for n, err, std in convergence_study():
    print(f'N = {n:>8d}   mean |error| = {err:.5f}   std = {std:.5f}')


## Step 3.3 Plot on log-log axes. Add to plots.py
def plot_convergence(results):
    ns = np.array([r[0] for r in results])
    errs = np.array([r[1] for r in results])

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.loglog(ns, errs, "o-", label="mean |error| (30 runs)")

    # Reference line c / sqrt(N), scaled to pass through the first point
    ref = errs[0] * np.sqrt(ns[0]) / np.sqrt(ns)
    ax.loglog(ns, ref, "--", color="gray", label=r"$1/\sqrt{N}$ reference")

    ax.set_xlabel("N (number of samples)")
    ax.set_ylabel("absolute error")
    ax.set_title("Monte Carlo error shrinks like 1/sqrt(N)")
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    return fig
