"""Phase 1/2: checksum + inspect raw datasets, and audit for cardiac cell-model entries.

Run with -I and explicit paths:  python -I scripts/inspect_raw.py
Writes SHA-256 manifests to data/manifests/ and prints a structural + cardiac-evidence report.
Treats the CSVs as untrusted data (no code executed from them).
"""
from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = {
    "lnp_atlas": ROOT / "data/raw/lnp_atlas/LNP_Atlas_DB_202509_v1.csv",
    "agile":     ROOT / "data/raw/agile/finetuning_set_smiles_plus_features.csv",
    "lnpdb":     ROOT / "data/raw/lnpdb/LNPDB.csv",
}
CARDIAC_TERMS = ["cardio", "cardiac", "myocard", "heart", "hipsc-cm", "ipsc-cm",
                 "cardiomyocyte", "hl-1", "h9c2", "ac16", "fibroblast", "endotheli"]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    manifests_dir = ROOT / "data/manifests"
    manifests_dir.mkdir(parents=True, exist_ok=True)

    for name, path in RAW.items():
        print("\n" + "=" * 70)
        print(f"DATASET: {name}  ->  {path.name}")
        if not path.exists():
            print("  MISSING — not downloaded.")
            continue
        digest = sha256(path)
        (manifests_dir / f"{name}.sha256").write_text(f"{digest}  {path.name}\n", encoding="utf-8")
        (manifests_dir / f"{name}.json").write_text(json.dumps({
            "dataset": name, "file": path.name, "bytes": path.stat().st_size,
            "sha256": digest, "retrieved": date.today().isoformat(),
        }, indent=2), encoding="utf-8")

        df = None
        for enc in ("utf-8", "cp1252", "latin-1"):
            try:
                df = pd.read_csv(path, low_memory=False, encoding=enc)
                print(f"  (read with encoding={enc})")
                break
            except UnicodeDecodeError:
                continue
        if df is None:
            df = pd.read_csv(path, low_memory=False, encoding="latin-1",
                             encoding_errors="replace")
            print("  (read with latin-1 + replace)")
        print(f"  shape: {df.shape[0]} rows x {df.shape[1]} cols   sha256={digest[:16]}...")
        print(f"  columns ({len(df.columns)}): {list(df.columns)[:30]}")

        # cardiac-evidence audit: scan object columns for cardiac terms
        hits = {}
        for col in df.columns:
            if df[col].dtype == object:
                try:
                    vals = df[col].astype(str).str.lower()
                except Exception:
                    continue
                mask = vals.apply(lambda v: any(t in v for t in CARDIAC_TERMS))
                n = int(mask.sum())
                if n:
                    examples = sorted(set(df.loc[mask, col].astype(str)))[:5]
                    hits[col] = (n, examples)
        if hits:
            print("  CARDIAC-TERM HITS:")
            for col, (n, ex) in hits.items():
                print(f"    [{col}] {n} rows; e.g. {ex}")
        else:
            print("  CARDIAC-TERM HITS: none")

        # try to surface a likely 'study/publication' grouping column
        group_like = [c for c in df.columns if any(k in c.lower()
                      for k in ["ref", "doi", "study", "pub", "source", "citation", "paper"])]
        print(f"  candidate grouping columns: {group_like}")
        # try to surface a likely cell-type column
        cell_like = [c for c in df.columns if any(k in c.lower()
                     for k in ["cell", "line", "model", "tissue", "organ"])]
        print(f"  candidate cell/model columns: {cell_like}")


if __name__ == "__main__":
    main()
