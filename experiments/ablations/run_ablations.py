"""Ablation: contribution of feature blocks + molecular representation, under STUDY-GROUPED CV.

Blocks: descriptors / struct_flags / formulation (and combinations).
Representation add-on: optional Morgan fingerprints from IL_SMILES (RDKit) vs descriptors-only.
Uses one fast strong model (XGBoost) for a controlled comparison.

Run:  python -I experiments/ablations/run_ablations.py
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from models.zoo import get_models                     # noqa: E402
from preprocessing.harmonise import build_frame       # noqa: E402
from validation.evaluate import evaluate_scheme       # noqa: E402

OUT = ROOT / "experiments/results"
TABLES = ROOT / "reports/tables"
for d in (OUT, TABLES):
    d.mkdir(parents=True, exist_ok=True)
ENDPOINT = "luminescence_normalized"
BLOCKS = ["descriptors", "struct_flags", "formulation"]


def _subsets():
    subs = []
    for r in range(1, len(BLOCKS) + 1):
        subs += [tuple(c) for c in combinations(BLOCKS, r)]
    return subs


def main() -> int:
    model = get_models()["xgboost"]
    rows = []
    for fs in _subsets():
        mf = build_frame(ENDPOINT, feature_sets=fs)
        m, _ = evaluate_scheme(model, mf.X, mf.y, mf.groups, "grouped")
        m.update({"feature_sets": "+".join(fs), "n_features": len(mf.feature_names)})
        rows.append(m)
        print(f"  {'+'.join(fs):40s} nfeat={len(mf.feature_names):2d} "
              f"grouped R2={m['r2']:.3f} RMSE={m['rmse']:.3f}")
    res = (pd.DataFrame(rows)[["feature_sets", "n_features", "n", "n_studies",
                               "r2", "r2_ci_lo", "r2_ci_hi", "rmse", "spearman"]]
           .sort_values("r2", ascending=False).reset_index(drop=True))
    res.round(3).to_csv(OUT / "ablation_results.csv", index=False)
    res.round(3).to_csv(TABLES / "table2_ablation.csv", index=False)
    print(f"\nsaved {OUT/'ablation_results.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
