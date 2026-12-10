"""Task 2 — Cardiac-evidence EXPLORATORY analysis (single study, hypothesis-generating).

Source: LNPDB rows from PMID 38424061 (in-vivo mouse, DNA-barcoded biodistribution, uptake).
We compute a heart-selectivity score = normalized_uptake(heart) - mean(other organs), for
ionizable-lipid compositions measured in heart AND >=1 non-cardiac organ.

HARD CAVEATS (printed + written): one study; mouse; biodistribution uptake (NOT functional RNA
delivery/expression); ORGAN-level (NOT cardiomyocyte cell-resolved); narrow chemistry library.
This produces NO validated cardiac-selective predictor. It defines the wet-lab validation need.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
LNPDB = ROOT / "data/raw/lnpdb/LNPDB.csv"
OUT = ROOT / "experiments/results"
FIGS = ROOT / "reports/figures"
for d in (OUT, FIGS):
    d.mkdir(parents=True, exist_ok=True)

PMID = 38424061.0
KEY = ["IL_name", "IL_molratio", "HL_name", "CHL_name", "PEG_name"]


def main() -> int:
    L = pd.read_csv(LNPDB, low_memory=False)
    s = L[(L["Publication_PMID"] == PMID) & (L["Experiment_method"] == "uptake")].copy()
    if s.empty:
        raise SystemExit("No cardiac uptake rows found — check LNPDB download.")
    s["compo"] = s[KEY].astype(str).agg("|".join, axis=1)
    s["val"] = pd.to_numeric(s["Experiment_value"], errors="coerce")

    piv = s.pivot_table(index="compo", columns="Model_target", values="val", aggfunc="mean")
    organs = list(piv.columns)
    others = [o for o in organs if o != "heart"]
    piv["heart_selectivity"] = piv["heart"] - piv[others].mean(axis=1)
    paired = piv.dropna(subset=["heart"]).copy()
    paired = paired[paired[others].notna().any(axis=1)]

    print(f"PMID {int(PMID)} | compositions paired (heart + >=1 organ): {len(paired)}")
    print(f"organs measured: {organs}")
    print(f"heart_selectivity range: {paired['heart_selectivity'].min():.3f} .. "
          f"{paired['heart_selectivity'].max():.3f}")
    top = paired.sort_values("heart_selectivity", ascending=False)
    cols = ["heart"] + others + ["heart_selectivity"]
    print("\nTop 10 heart-selective compositions (EXPLORATORY, single-study):")
    print(top[cols].head(10).round(3).to_string())

    top.round(4).to_csv(OUT / "cardiac_selectivity_exploratory.csv")
    _figure(top, others)

    caveats = (
        "CARDIAC RESULT CAVEATS (binding):\n"
        "- Single study (PMID 38424061); n_studies=1 -> NOT generalisable.\n"
        "- Mouse in-vivo, not human.\n"
        "- DNA-barcode biodistribution UPTAKE, not functional RNA delivery/expression.\n"
        "- ORGAN-level (heart tissue), not cardiomyocyte cell-resolved; no cell-type control.\n"
        "- Narrow ionizable-lipid library on a shared DOPE/Chol/DMPE-PEG2000 backbone.\n"
        "- These scores are HYPOTHESIS-GENERATING only; they rank candidates for wet-lab testing.\n"
        "- NO validated cardiac-selective predictor is claimed or produced.\n")
    (OUT / "cardiac_caveats.txt").write_text(caveats, encoding="utf-8")
    print("\n" + caveats)
    return 0


def _figure(top, others):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(top["heart_selectivity"].dropna(), bins=15, color="#b02a37", alpha=0.85)
    ax.axvline(0, color="k", lw=1)
    ax.set_xlabel("heart selectivity  (uptake_heart - mean other organs, normalized)")
    ax.set_ylabel("# compositions")
    ax.set_title("EXPLORATORY cardiac selectivity — PMID 38424061 (single study, mouse, uptake)")
    plt.tight_layout()
    plt.savefig(FIGS / "fig3_cardiac_selectivity_exploratory.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    sys.exit(main())
