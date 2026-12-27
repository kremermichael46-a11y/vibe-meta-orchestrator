"""Optional bridge to the Invaria Holonomy repo.
If the invaria-agentic package/repo is available, deeper persistence checks can be used.
"""
try:
    # When both codebases live side-by-side or invaria is installed
    from scripts.check_persistence import compute_persistence, h1_survival_ratio
    INVARIA_AVAILABLE = True
except ImportError:
    INVARIA_AVAILABLE = False

def deep_holonomy_check(embeddings_before, embeddings_after) -> dict:
    if not INVARIA_AVAILABLE:
        return {"available": False, "note": "Invaria persistence module not importable"}
    diag_b = compute_persistence(embeddings_before)
    diag_a = compute_persistence(embeddings_after)
    ratio = h1_survival_ratio(diag_b, diag_a)
    return {"available": True, "h1_survival": ratio}
