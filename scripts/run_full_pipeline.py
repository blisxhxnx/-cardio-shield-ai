"""One-command reproduction entry point (scaffold).

Currently a guarded stub: the project is in PHASE 0. Each stage below raises
NotImplementedError until it is built, so the pipeline can never silently
'succeed' on fake data. Wire stages up phase by phase.
"""
from __future__ import annotations

import sys

STAGES = [
    ("acquire", "scripts/download_datasets.py — download + checksum official datasets"),
    ("preprocess", "src/preprocessing — harmonise units, names, SMILES; dedup; log missingness"),
    ("features", "src/features + src/chemistry — RDKit descriptors / fingerprints"),
    ("baselines", "src/models — Stage-1 baseline regressors"),
    ("validate", "src/validation — grouped / LOSO / scaffold / cross-DB external"),
    ("uncertainty", "src/uncertainty — bootstrap/conformal + applicability domain"),
    ("explain", "src/explainability — SHAP / permutation importance"),
    ("report", "src/reporting — figures, tables, reproducibility report"),
]


def main() -> int:
    print("CARDIO-SHIELD full pipeline — PHASE 0 scaffold.\n")
    for name, desc in STAGES:
        print(f"[ ] {name:12s} {desc}")
    print("\nPipeline not yet runnable. Build stages in order; do not skip or fake data.")
    # Intentional: refuse to exit 0 as if a real run happened.
    raise NotImplementedError("Pipeline stages not implemented (Phase 0).")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except NotImplementedError as e:
        print(f"\nSTOP: {e}")
        sys.exit(2)
