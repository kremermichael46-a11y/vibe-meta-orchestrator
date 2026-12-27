"""Lightweight Holonomy / persistence gate (Invaria-inspired).
Uses only numpy so the scaffold stays lightweight.
Replace with real GUDHI calls when deeper topology is required.
"""
import numpy as np

def simple_trajectory_score(embeddings: list) -> float:
    """Proxy for H1 survival: higher = more stable trajectory."""
    if len(embeddings) < 2:
        return 1.0
    arr = np.array(embeddings)
    # Variance of successive differences as instability proxy
    diffs = np.diff(arr, axis=0)
    instability = np.mean(np.linalg.norm(diffs, axis=1))
    score = 1.0 / (1.0 + instability)
    return float(np.clip(score, 0.0, 1.0))

def holonomy_ok(embeddings: list, threshold: float = 0.75) -> bool:
    return simple_trajectory_score(embeddings) >= threshold
