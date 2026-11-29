"""Basic PSI drift utility for comparing reference/current numeric distributions."""
import numpy as np
import pandas as pd

def psi(reference, current, bins=10):
    reference = pd.Series(reference).dropna().astype(float)
    current = pd.Series(current).dropna().astype(float)
    if reference.empty or current.empty:
        raise ValueError("Both distributions must contain numeric values")
    edges = np.unique(np.quantile(reference, np.linspace(0, 1, bins + 1)))
    if len(edges) < 3:
        edges = np.linspace(reference.min(), reference.max() + 1e-9, bins + 1)
    edges[0], edges[-1] = -np.inf, np.inf
    ref_pct = np.histogram(reference, bins=edges)[0] / len(reference)
    cur_pct = np.histogram(current, bins=edges)[0] / len(current)
    ref_pct = np.clip(ref_pct, 1e-6, None)
    cur_pct = np.clip(cur_pct, 1e-6, None)
    return float(np.sum((cur_pct - ref_pct) * np.log(cur_pct / ref_pct)))

if __name__ == "__main__":
    print("PSI utility ready. Integrate with numeric feature monitoring data.")
