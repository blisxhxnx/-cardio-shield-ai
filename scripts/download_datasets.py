"""Download the three open LNP datasets from official sources, then checksum.

Sources (verified 2026-12-10, all CC BY 4.0):
  LNP Atlas : Zenodo 10.5281/zenodo.17243732  (Scientific Data 2025)
  LNPDB     : github.com/evancollins1/LNPDB    (Nature Communications 2026)
  AGILE     : Zenodo 10.5281/zenodo.21422889   (Nature Communications 2024)

HARD RULES:
  * Official sources only; never fabricate or substitute synthetic data.
  * Preserve raw files; write SHA-256 + a retrieval manifest.
  * On any failure, report clearly and exit non-zero (no silent skip).

Run:  python -I scripts/download_datasets.py
"""
from __future__ import annotations

import hashlib
import json
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FILES = [
    ("lnp_atlas", "LNP_Atlas_DB_202509_v1.csv",
     "https://zenodo.org/api/records/17243733/files/LNP_Atlas_DB_202509_v1.csv/content",
     "CC BY 4.0 (Zenodo 10.5281/zenodo.17243732)"),
    ("agile", "finetuning_set_smiles_plus_features.csv",
     "https://zenodo.org/api/records/21422889/files/finetuning_set_smiles_plus_features.csv/content",
     "CC BY 4.0 (Zenodo 10.5281/zenodo.21422889)"),
    ("lnpdb", "LNPDB.csv",
     "https://raw.githubusercontent.com/evancollins1/LNPDB/main/data/LNPDB_for_LiON/LNPDB.csv",
     "CC BY 4.0 (Nature Communications 2026; github.com/evancollins1/LNPDB)"),
]
UA = "cardio-shield-ai-research/0.1 (open dataset retrieval)"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    manifests = ROOT / "data/manifests"
    manifests.mkdir(parents=True, exist_ok=True)
    failures = []
    for name, fname, url, licence in FILES:
        dest_dir = ROOT / "data/raw" / name
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / fname
        print(f"[{name}] {licence}\n  -> {url}")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r, dest.open("wb") as out:
                out.write(r.read())
            digest = sha256(dest)
            (manifests / f"{name}.sha256").write_text(
                f"{digest}  {fname}\n", encoding="utf-8")
            (manifests / f"{name}.json").write_text(json.dumps({
                "dataset": name, "file": fname, "bytes": dest.stat().st_size,
                "sha256": digest, "source": url, "licence": licence,
                "retrieved": date.today().isoformat(),
            }, indent=2), encoding="utf-8")
            print(f"  OK {dest.stat().st_size:,} bytes  sha256={digest[:16]}...")
        except Exception as e:  # noqa: BLE001
            print(f"  FAILED: {e}")
            failures.append(name)

    if failures:
        print(f"\nFAILED datasets: {failures}. Resolve before running the pipeline. "
              f"Do NOT substitute synthetic data.")
        return 1
    print("\nAll datasets downloaded + checksummed -> data/manifests/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
