## Step 2.5 Plot the points
import matplotlib.pyplot as plt
import numpy as np

def plot_pi_points(x, y, inside, estimate):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.scatter(x[inside], y[inside], s=2, color="tab:blue", label="inside")
    ax.scatter(x[~inside], y[~inside], s=2, color="tab:red", label="outside")
    ax.set_aspect("equal")
    ax.set_title(f"pi = {estimate:.4f} (N = {len(x)})")
    ax.legend(loc="upper right", markerscale=5)
    return fig