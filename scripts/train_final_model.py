"""Train and persist the deployable model bundle for the app.

Bundle = bootstrap ensemble (XGBoost base) + applicability domain + feature list,
trained on the full `luminescence_normalized` endpoint. Predictions are delivery-
efficiency ESTIMATES with uncertainty, not measurements. Saved to models/.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from models.zoo import get_models                     # noqa: E402
from preprocessing.harmonise import build_frame       # noqa: E402
from uncertainty.ensemble import ApplicabilityDomain, BootstrapEnsemble  # noqa: E402

OUT = ROOT / "models"
OUT.mkdir(parents=True, exist_ok=True)
ENDPOINT = "luminescence_normalized"


def main() -> int:
    mf = build_frame(ENDPOINT)
    base = get_models()["xgboost"]
    print(f"training ensemble on {len(mf.y)} rows / {mf.groups.nunique()} studies ...")
    ens = BootstrapEnsemble(base, n_estimators=20).fit(mf.X, mf.y)
    ad = ApplicabilityDomain(k=5, percentile=95.0).fit(mf.X)

    bundle = {
        "endpoint": ENDPOINT,
        "feature_names": mf.feature_names,
        "ensemble": ens,
        "applicability_domain": ad,
        "feature_medians": mf.X.median(numeric_only=True).to_dict(),
        "y_stats": {"min": float(mf.y.min()), "max": float(mf.y.max()),
                    "mean": float(mf.y.mean()), "std": float(mf.y.std())},
        "n_train": int(len(mf.y)), "n_studies": int(mf.groups.nunique()),
        "provenance": "LNPDB luminescence_normalized; CC BY 4.0; predictions are estimates.",
    }
    joblib.dump(bundle, OUT / "luminescence_model.joblib")
    (OUT / "luminescence_model.meta.json").write_text(json.dumps(
        {k: bundle[k] for k in ("endpoint", "feature_names", "feature_medians",
                                 "y_stats", "n_train", "n_studies", "provenance")},
        indent=2), encoding="utf-8")
    print(f"saved bundle -> {OUT/'luminescence_model.joblib'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
