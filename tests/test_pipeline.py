"""Unit + integration tests. Synthetic data here is for SOFTWARE TESTING ONLY
(never used in scientific claims), per project integrity rules.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from models.zoo import get_models                                  # noqa: E402
from uncertainty.ensemble import ApplicabilityDomain, BootstrapEnsemble  # noqa: E402
from validation.evaluate import _metrics, evaluate_scheme         # noqa: E402

LNPDB = ROOT / "data/raw/lnpdb/LNPDB.csv"
_real = LNPDB.exists()


def _toy(n=300, seed=0):
    rng = np.random.default_rng(seed)
    X = pd.DataFrame({"a": rng.normal(size=n), "b": rng.normal(size=n),
                      "c": rng.normal(size=n)})
    y = pd.Series(2 * X["a"] - X["b"] + rng.normal(scale=0.3, size=n))
    groups = pd.Series(rng.integers(0, 6, size=n))
    return X, y, groups


def test_metrics_perfect():
    y = pd.Series([1.0, 2.0, 3.0, 4.0])
    m = _metrics(y, y)
    assert m["mae"] == pytest.approx(0.0)
    assert m["r2"] == pytest.approx(1.0)


def test_models_build_and_fit():
    X, y, _ = _toy()
    for name, model in get_models().items():
        model.fit(X, y)
        p = model.predict(X)
        assert p.shape == (len(y),)


@pytest.mark.parametrize("scheme", ["random", "grouped", "loso"])
def test_evaluate_schemes(scheme):
    X, y, groups = _toy()
    model = get_models()["ridge"]
    m, pred = evaluate_scheme(model, X, y, groups, scheme)
    assert m["n"] == len(y)
    assert not np.isnan(pred).any()
    assert "r2_ci_lo" in m and m["r2_ci_lo"] <= m["r2_ci_hi"]


def test_bootstrap_ensemble_uncertainty():
    X, y, _ = _toy()
    ens = BootstrapEnsemble(get_models()["ridge"], n_estimators=8).fit(X, y)
    mean, std = ens.predict(X)
    assert mean.shape == std.shape == (len(y),)
    assert (std >= 0).all()


def test_applicability_domain_flags_outliers():
    X, _, _ = _toy()
    ad = ApplicabilityDomain(k=5).fit(X)
    far = pd.DataFrame({"a": [50.0], "b": [50.0], "c": [50.0]})
    assert ad.in_domain(X).mean() > 0.8          # most training in-domain
    assert not ad.in_domain(far)[0]              # extreme point out-of-domain


@pytest.mark.skipif(not _real, reason="LNPDB not downloaded")
def test_real_frame_no_target_nan_and_grouped():
    from preprocessing.harmonise import build_frame
    mf = build_frame("luminescence_normalized")
    assert len(mf.y) > 1000
    assert not mf.y.isna().any()
    assert mf.groups.nunique() >= 5
    assert len(mf.feature_names) >= 10


@pytest.mark.skipif(not _real, reason="LNPDB not downloaded")
def test_cardiac_single_study_only():
    """Guard the integrity claim: cardiac uptake evidence must be exactly ONE study."""
    L = pd.read_csv(LNPDB, low_memory=False)
    heart = L[L["Model_target"].astype(str).str.lower() == "heart"]
    assert heart["Publication_PMID"].nunique() == 1
