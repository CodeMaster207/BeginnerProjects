
import numpy as np
from scipy import integrate as sp_integrate
from . import make_rng

def mc_integrate(f, a, b, n, rng=None):
    """Estimate the integral of f over [a, b] with n random samples.
    
    Returns (estimates, half_width) where the 95% CI is estimate +- half_width.
    """
    if rng is None:
        rng = make_rng()
    x = rng.uniform(a, b, n)
    fx = f(x)
    estimate = (b - a) * fx.mean()
    std_error = (b - a) * fx.std(ddof=1) / np.sqrt(n)
    return estimate, 1.96 * std_error

## Step 4.2: Compare against exact answers and SciPy.
if __name__ == "__main__":
    tests = [
        ("x^2 on [0,1]", lambda x: x**2, 0, 1, 1/3),
        ("sin(x) on [0, pi]", np.sin, 0, np.pi, 2.0),
    ]
    for name, f, a, b, exact in tests:
        est, hw = mc_integrate(f, a, b, 100000)
        quad_val, _ = sp_integrate.quad(f, a, b)
        covered = abs(est - exact) <= hw
        print(f"{name:18s} MC = {est:.5f} +- {hw:.5f} quad = {quad_val:.5f} exact = {exact:.5f} exact in CI: {covered}")
