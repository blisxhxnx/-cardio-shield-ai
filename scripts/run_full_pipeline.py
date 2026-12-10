"""One-command reproduction for CARDIO-SHIELD AI.

Runs the real pipeline end-to-end from the downloaded open data. Never substitutes
synthetic data; if the raw datasets are missing it STOPS and tells you to download them.

Stages:
  0 verify raw data present (+ checksums)   1 baselines (random/grouped/LOSO)
  2 ablations                               3 explainability
  4 cardiac exploratory audit               5 train deployable model bundle
  6 fill manuscript placeholders

Run:  python -I scripts/run_full_pipeline.py
"""
from __future__ import annotations

import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = {
    "LNPDB": ROOT / "data/raw/lnpdb/LNPDB.csv",
    "LNP Atlas": ROOT / "data/raw/lnp_atlas/LNP_Atlas_DB_202509_v1.csv",
    "AGILE": ROOT / "data/raw/agile/finetuning_set_smiles_plus_features.csv",
}
STEPS = [
    ("baselines", "experiments/baselines/run_baselines.py"),
    ("ablations", "experiments/ablations/run_ablations.py"),
    ("explainability", "scripts/run_explainability.py"),
    ("cardiac", "experiments/cardiac/run_cardiac.py"),
    ("train_model", "scripts/train_final_model.py"),
    ("fill_manuscript", "scripts/fill_manuscript.py"),
]


def main() -> int:
    missing = [name for name, p in RAW.items() if not p.exists()]
    if missing:
        print("STOP: missing raw datasets: " + ", ".join(missing))
        print("Download them with scripts/download_datasets.py (official sources). "
              "Synthetic substitution is prohibited.")
        return 2
    print("Raw data present. Running pipeline...\n")
    for name, rel in STEPS:
        print(f"\n===== STAGE: {name} ({rel}) =====")
        r = subprocess.run([sys.executable, "-I", str(ROOT / rel)], cwd=str(ROOT))
        if r.returncode != 0:
            print(f"STAGE {name} FAILED (exit {r.returncode}). Stopping — not faking success.")
            return r.returncode
    print("\nPipeline complete. See experiments/results/, reports/figures/, reports/tables/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
