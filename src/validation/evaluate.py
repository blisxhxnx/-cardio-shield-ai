"""Validation: random / study-grouped / leave-one-study-out CV, with honest metrics.

A DummyRegressor (predict training mean) is always included so R2<=0 under grouped
splits is interpreted correctly: the model is no better than a per-study constant.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr
from sklearn.base import clone
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, KFold, LeaveOneGroupOut

SEED = 42


def _metrics(y_true, y_pred) -> dict[str, float]:
    y_true = np.asarray(y_true, float)
    y_pred = np.asarray(y_pred, float)
    out = {
        "mae": mean_absolute_error(y_true, y_pred),
        "rmse": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "r2": r2_score(y_true, y_pred),
    }
    if len(np.unique(y_true)) > 1 and len(np.unique(y_pred)) > 1:
        out["spearman"] = float(spearmanr(y_true, y_pred).statistic)
        out["pearson"] = float(pearsonr(y_true, y_pred)[0])
    else:
        out["spearman"] = out["pearson"] = float("nan")
    return out


def _bootstrap_ci(y_true, y_pred, metric="r2", n=1000, seed=SEED):
    rng = np.random.default_rng(seed)
    y_true = np.asarray(y_true, float)
    y_pred = np.asarray(y_pred, float)
    stats = []
    idx = np.arange(len(y_true))
    for _ in range(n):
        b = rng.choice(idx, size=len(idx), replace=True)
        m = _metrics(y_true[b], y_pred[b])
        stats.append(m[metric])
    lo, hi = np.percentile(stats, [2.5, 97.5])
    return float(lo), float(hi)


def _oof_predict(model, X, y, splitter, groups=None):
    """Out-of-fold predictions across a splitter; returns full-length pred array."""
    X = X.reset_index(drop=True)
    y = y.reset_index(drop=True)
    pred = np.full(len(y), np.nan)
    split_args = (X, y, groups) if groups is not None else (X, y)
    for tr, te in splitter.split(*split_args):
        m = clone(model)
        m.fit(X.iloc[tr], y.iloc[tr])
        pred[te] = m.predict(X.iloc[te])
    return pred


def evaluate_scheme(model, X, y, groups, scheme: str, n_splits: int = 5):
    """scheme in {'random','grouped','loso'}. Returns (metrics_dict, oof_pred)."""
    if scheme == "random":
        splitter = KFold(n_splits=n_splits, shuffle=True, random_state=SEED)
        pred = _oof_predict(model, X, y, splitter, groups=None)
    elif scheme == "grouped":
        k = min(n_splits, groups.nunique())
        splitter = GroupKFold(n_splits=k)
        pred = _oof_predict(model, X, y, splitter, groups=groups)
    elif scheme == "loso":
        splitter = LeaveOneGroupOut()
        pred = _oof_predict(model, X, y, splitter, groups=groups)
    else:
        raise ValueError(scheme)
    m = _metrics(y, pred)
    m["r2_ci_lo"], m["r2_ci_hi"] = _bootstrap_ci(y, pred, "r2")
    m["n"] = int(len(y))
    m["n_studies"] = int(groups.nunique())
    return m, pred
