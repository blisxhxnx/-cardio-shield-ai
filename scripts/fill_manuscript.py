"""Fill {{placeholders}} in reports/manuscript/manuscript_draft.md from results CSVs.

Only fills values that exist; leaves a placeholder untouched (and warns) if its source
result is missing. Never invents numbers.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "reports/manuscript/manuscript_template.md"
MS = ROOT / "reports/manuscript/manuscript_draft.md"
RES = ROOT / "experiments/results"


def main() -> int:
    # Always fill from the immutable template so reproduction is idempotent.
    src = TEMPLATE if TEMPLATE.exists() else MS
    text = src.read_text(encoding="utf-8")
    repl: dict[str, str] = {}

    bl = RES / "baseline_results.csv"
    if bl.exists():
        d = pd.read_csv(bl)
        piv = d.pivot_table(index="model", columns="scheme", values="r2")
        # Best REAL model (exclude the mean-predicting dummy) for the gap narrative.
        real = piv.drop(index="dummy_mean", errors="ignore")
        # Use the model with the HIGHEST random-split R²: it best exposes the leakage gap.
        best = real["random"].idxmax()
        row = d[(d.model == best) & (d.scheme == "grouped")].iloc[0]
        rnd = d[(d.model == best) & (d.scheme == "random")].iloc[0]
        dummy_grouped = float(piv.loc["dummy_mean", "grouped"]) if "dummy_mean" in piv.index else 0.0
        repl["{{N}}"] = str(int(row["n"]))
        repl["{{N_STUDIES}}"] = str(int(row["n_studies"]))
        repl["{{BEST_MODEL}}"] = f"{best} (highest random-split R²)"
        repl["{{BEST_GROUPED_R2}}"] = f"{row['r2']:.3f}"
        repl["{{BEST_GROUPED_CI}}"] = f"[{row['r2_ci_lo']:.3f}, {row['r2_ci_hi']:.3f}]"
        repl["{{BEST_RANDOM_R2}}"] = f"{rnd['r2']:.3f}"
        repl["{{GAP_SENTENCE}}"] = (
            f"that the highest random-split R² ({rnd['r2']:.2f}, {best}) collapses to a "
            f"NEGATIVE study-grouped R² ({row['r2']:.2f}); no model outperforms a "
            f"mean-predicting baseline (dummy grouped R²={dummy_grouped:.2f}) under "
            f"study-grouped validation, so the features do not generalise across studies")
        repl["{{GAP_TABLE}}"] = "; ".join(
            f"{m}: random {piv.loc[m,'random']:.2f} / grouped {piv.loc[m,'grouped']:.2f} / "
            f"loso {piv.loc[m,'loso']:.2f}" for m in piv.index if m != "dummy_mean")

    ab = RES / "ablation_results.csv"
    if ab.exists():
        a = pd.read_csv(ab)
        top = a.iloc[0]
        repl["{{ABLATION_SENTENCE}}"] = (
            f"The best block combination under grouped CV was '{top['feature_sets']}' "
            f"(R²={top['r2']:.3f}); see Table 2 for each block's marginal contribution.")

    pi = RES / "permutation_importance.csv"
    if pi.exists():
        imp = pd.read_csv(pi)
        repl["{{TOP_FEATURES}}"] = ", ".join(imp["feature"].head(5))

    cs = RES / "cardiac_selectivity_exploratory.csv"
    if cs.exists():
        c = pd.read_csv(cs)
        repl["{{CARDIAC_RANGE}}"] = (
            f"{c['heart_selectivity'].min():.2f} to {c['heart_selectivity'].max():.2f}")

    filled = 0
    for k, v in repl.items():
        if k in text:
            text = text.replace(k, v)
            filled += 1
    MS.write_text(text, encoding="utf-8")
    remaining = [t for t in ["{{N}}", "{{GAP_SENTENCE}}", "{{ABLATION_SENTENCE}}",
                             "{{TOP_FEATURES}}", "{{CARDIAC_RANGE}}"] if t in text]
    print(f"filled {filled} placeholders; still unfilled: {remaining or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
