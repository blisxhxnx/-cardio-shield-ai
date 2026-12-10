"""Baseline model zoo. Each model is a leakage-safe sklearn Pipeline
(median impute -> scale -> estimator). Tree models skip scaling.
"""
from __future__ import annotations

from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR
from xgboost import XGBRegressor

try:
    from lightgbm import LGBMRegressor
    _HAS_LGBM = True
except Exception:  # pragma: no cover
    _HAS_LGBM = False

SEED = 42


def _linear(est):
    return Pipeline([("impute", SimpleImputer(strategy="median")),
                     ("scale", StandardScaler()), ("model", est)])


def _tree(est):
    return Pipeline([("impute", SimpleImputer(strategy="median")), ("model", est)])


def get_models() -> dict[str, Pipeline]:
    models = {
        "ridge": _linear(Ridge(alpha=1.0, random_state=SEED)),
        "svr": _linear(SVR(C=1.0, epsilon=0.1)),
        "mlp": _linear(MLPRegressor(hidden_layer_sizes=(128, 64), max_iter=400,
                                    early_stopping=True, random_state=SEED)),
        "random_forest": _tree(RandomForestRegressor(
            n_estimators=120, max_depth=18, n_jobs=-1, random_state=SEED)),
        "extra_trees": _tree(ExtraTreesRegressor(
            n_estimators=120, max_depth=18, n_jobs=-1, random_state=SEED)),
        "xgboost": _tree(XGBRegressor(
            n_estimators=300, max_depth=5, learning_rate=0.07,
            subsample=0.8, colsample_bytree=0.8, n_jobs=-1,
            tree_method="hist", random_state=SEED, verbosity=0)),
    }
    if _HAS_LGBM:
        models["lightgbm"] = _tree(LGBMRegressor(
            n_estimators=400, learning_rate=0.07, num_leaves=47,
            subsample=0.8, colsample_bytree=0.8, n_jobs=-1,
            random_state=SEED, verbose=-1))
    return models
