"""Baseline experiment: predict LNPDB `luminescence_normalized` from IL structure +
formulation, under random / study-grouped / leave-one-study-out validation.

Headline scientific output: the GENERALISATION GAP (random >> grouped ~ LOSO), which
quantifies how optimistic naive random-split scores are. Saves a results table + figures.

Run:  python -I experiments/baselines/run_baselines.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from models.zoo import get_models                     # noqa: E402
from preprocessing.harmonise import build_frame       # noqa: E402
from validation.evaluate import evaluate_scheme       # noqa: E402
from sklearn.dummy import DummyRegressor               # noqa: E402

RESULTS = ROOT / "experiments/results"
FIGS = ROOT / "reports/figures"
TABLES = ROOT / "reports/tables"
for d in (RESULTS, FIGS, TABLES):
    d.mkdir(parents=True, exist_ok=True)

ENDPOINT = "luminescence_normalized"
SCHEMES = ["random", "grouped", "loso"]


def main() -> int:
    mf = build_frame(ENDPOINT)
    print(mf)
    print(f"features: {mf.feature_names}")

    models = get_models()
    # SVR is O(n^2) and MLP is slow under 31-fold LOSO; skip for large endpoints
    # (both remain available in the zoo for small endpoints / other experiments).
    if len(mf.y) > 5000:
        models.pop("svr", None)
        models.pop("mlp", None)
    models["dummy_mean"] = DummyRegressor(strategy="mean")

    rows = []
    best = {"grouped_r2": -np.inf, "name": None, "pred": None}
    for name, model in models.items():
        for scheme in SCHEMES:
            m, pred = evaluate_scheme(model, mf.X, mf.y, mf.groups, scheme)
            m.update({"model": name, "scheme": scheme, "endpoint": ENDPOINT})
            rows.append(m)
            print(f"  {name:14s} {scheme:8s} R2={m['r2']:.3f} "
                  f"[{m['r2_ci_lo']:.3f},{m['r2_ci_hi']:.3f}] "
                  f"RMSE={m['rmse']:.3f} Spearman={m.get('spearman',float('nan')):.3f}")
            if scheme == "grouped" and m["r2"] > best["grouped_r2"]:
                best = {"grouped_r2": m["r2"], "name": name, "pred": pred}

    res = pd.DataFrame(rows)[
        ["endpoint", "model", "scheme", "n", "n_studies", "mae", "rmse",
         "r2", "r2_ci_lo", "r2_ci_hi", "spearman", "pearson"]]
    out_csv = RESULTS / "baseline_results.csv"
    res.to_csv(out_csv, index=False)
    res.round(3).to_csv(TABLES / "table1_baselines.csv", index=False)
    print(f"\nsaved {out_csv}")
    print(f"best grouped model: {best['name']} (R2={best['grouped_r2']:.3f})")

    _figures(res, mf, best)
    return 0


def _figures(res, mf, best):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    # Fig 1: generalisation gap (R2 by scheme, per model)
    piv = res.pivot_table(index="model", columns="scheme", values="r2")
    piv = piv.reindex(columns=SCHEMES)
    ax = piv.plot(kind="bar", figsize=(10, 5))
    ax.axhline(0, color="k", lw=0.8)
    ax.set_ylabel("R² (out-of-fold)")
    ax.set_title(f"Generalisation gap — {mf.endpoint} (n={len(mf.y)}, {mf.groups.nunique()} studies)")
    plt.tight_layout()
    plt.savefig(FIGS / "fig1_generalisation_gap.png", dpi=150)
    plt.close()

    # Fig 2: parity for best grouped model
    if best["pred"] is not None:
        fig, a = plt.subplots(figsize=(5, 5))
        a.scatter(mf.y, best["pred"], s=6, alpha=0.3)
        lim = [min(mf.y.min(), np.nanmin(best["pred"])), max(mf.y.max(), np.nanmax(best["pred"]))]
        a.plot(lim, lim, "r--", lw=1)
        a.set_xlabel("measured (normalized luminescence)")
        a.set_ylabel("predicted (study-grouped OOF)")
        a.set_title(f"{best['name']} — grouped CV")
        plt.tight_layout()
        plt.savefig(FIGS / "fig2_parity_best_grouped.png", dpi=150)
        plt.close()
    print(f"saved figures -> {FIGS}")


if __name__ == "__main__":
    sys.exit(main())
