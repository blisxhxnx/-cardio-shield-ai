"""Explainability: permutation importance (model-agnostic) + optional SHAP for trees.

Interpretation rule (enforced in reporting): feature importance != causation.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance

SEED = 42


def permutation_importances(model, X, y, n_repeats: int = 10) -> pd.DataFrame:
    r = permutation_importance(model, X, y, n_repeats=n_repeats,
                               random_state=SEED, scoring="r2")
    return (pd.DataFrame({"feature": list(X.columns),
                          "importance_mean": r.importances_mean,
                          "importance_std": r.importances_std})
            .sort_values("importance_mean", ascending=False)
            .reset_index(drop=True))


def shap_summary(model, X, max_display: int = 15):
    """Return (shap_values, X_sample) for a fitted tree pipeline, or None if unavailable."""
    try:
        import shap
    except Exception:  # pragma: no cover
        return None
    # locate the final estimator in a sklearn Pipeline
    est = model.named_steps["model"] if hasattr(model, "named_steps") else model
    # transform X through preprocessing if pipeline
    Xt = X
    if hasattr(model, "named_steps"):
        steps = [s for name, s in model.named_steps.items() if name != "model"]
        for s in steps:
            Xt = s.transform(Xt)
        Xt = pd.DataFrame(Xt, columns=X.columns)
    try:
        explainer = shap.TreeExplainer(est)
        sv = explainer.shap_values(Xt)
        return sv, Xt
    except Exception:
        return None
