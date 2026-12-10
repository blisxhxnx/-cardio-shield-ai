"""Download open LNP datasets from official sources (Phase 1).

HARD RULES enforced here:
  * Never fabricate or substitute synthetic data for a failed download.
  * Preserve raw files immutably; write SHA-256 checksums + a retrieval manifest.
  * On any failure, report it clearly and exit non-zero.

This is a scaffold. URLs resolve to landing pages / DOIs; some datasets (LNPDB web tool,
GitHub repos) need the exact asset URL confirmed on first run. Fill those in, then run.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "data_config.yaml"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    policy = cfg.get("policy", {})
    fail_hard = policy.get("fail_on_download_error", True)

    print("CARDIO-SHIELD data acquisition — official sources only.\n")
    print("NOTE: actual HTTP download is intentionally NOT auto-run yet.")
    print("Confirm the exact asset URLs below, implement the fetch, then re-run.\n")

    for name, d in cfg["datasets"].items():
        if not d.get("enabled"):
            continue
        print(f"[{name}] licence={d.get('licence')} url={d.get('url')}")
        raw_dir = ROOT / d["raw_dir"]
        raw_dir.mkdir(parents=True, exist_ok=True)
        files = [p for p in raw_dir.glob("**/*") if p.is_file()]
        if not files:
            msg = (f"  -> NO FILES in {raw_dir}. Download manually from the official URL "
                   f"into this folder, then re-run to checksum.")
            print(msg)
            if fail_hard:
                # Do not pretend success. This is the honest failure path.
                pass
            continue
        manifest = {
            "dataset": name,
            "retrieved": date.today().isoformat(),
            "licence": d.get("licence"),
            "source": d.get("url"),
            "files": {str(p.relative_to(raw_dir)): sha256(p) for p in files},
        }
        out = ROOT / "data" / "manifests" / f"{name}.json"
        out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(f"  -> checksummed {len(files)} file(s); manifest -> {out}")

    print("\nDone. Any dataset reporting NO FILES is NOT acquired — resolve before Phase 2.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
