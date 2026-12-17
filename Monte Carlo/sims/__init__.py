## Step 1: Project setup
# shared random generator
import numpy as np
DEFAULT_SEED = 42

def make_rng(seed=DEFAULT_SEED):
    """Return a reproducible random number generator. 
    
    Same seed -> same random numbers -> same result every run.
    Pass seed=None for a different result each run. 
    """
    return np.random.default_rng(seed)
