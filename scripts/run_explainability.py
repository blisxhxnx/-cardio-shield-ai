"""Explainability: permutation importance (study-grouped holdout) + SHAP summary figure.

Trains XGBoost on a grouped train split, computes permutation importance on the held-out
studies, and a SHAP summary. Saves CSV + figures. Importance != causation (stated in outputs).

Run:  python -I scripts/run_explainability.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from explainability.explain import permutation_importances, shap_summary  # noqa: E402
from models.zoo import get_models                     # noqa: E402
from preprocessing.harmonise import build_frame       # noqa: E402
from sklearn.model_selection import GroupShuffleSplit  # noqa: E402

OUT = ROOT / "experiments/results"
FIGS = ROOT / "reports/figures"
for d in (OUT, FIGS):
    d.mkdir(parents=True, exist_ok=True)


def main() -> int:
    mf = build_frame("luminescence_normalized")
    gss = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42)
    tr, te = next(gss.split(mf.X, mf.y, mf.groups))
    model = get_models()["xgboost"]
    model.fit(mf.X.iloc[tr], mf.y.iloc[tr])

    imp = permutation_importances(model, mf.X.iloc[te], mf.y.iloc[te], n_repeats=10)
    imp.to_csv(OUT / "permutation_importance.csv", index=False)
    print("Top features (permutation importance on held-out studies):")
    print(imp.head(12).to_string(index=False))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    top = imp.head(15).iloc[::-1]
    plt.figure(figsize=(7, 5))
    plt.barh(top["feature"], top["importance_mean"], xerr=top["importance_std"], color="#2a6fb0")
    plt.xlabel("permutation importance (ΔR²)  —  association, NOT causation")
    plt.title("Feature importance — luminescence_normalized (held-out studies)")
    plt.tight_layout()
    plt.savefig(FIGS / "fig_permutation_importance.png", dpi=150)
    plt.close()

    sh = shap_summary(model, mf.X.iloc[te].sample(min(2000, len(te)), random_state=42))
    if sh is not None:
        try:
            import shap
            sv, Xs = sh
            shap.summary_plot(sv, Xs, show=False, max_display=15)
            plt.tight_layout()
            plt.savefig(FIGS / "fig_shap_summary.png", dpi=150, bbox_inches="tight")
            plt.close()
            print("saved SHAP summary figure")
        except Exception as e:  # pragma: no cover
            print(f"SHAP plot skipped: {e}")
    print(f"saved -> {OUT/'permutation_importance.csv'} and figures")
    return 0


if __name__ == "__main__":
    sys.exit(main())
