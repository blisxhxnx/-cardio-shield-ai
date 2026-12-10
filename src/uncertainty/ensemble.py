"""Uncertainty + applicability domain (AD).

- BootstrapEnsemble: trains N bootstrap replicas; prediction = mean, uncertainty = std.
- Applicability domain: k-NN distance in standardized feature space. A test point far
  from training data (distance above a training-derived percentile) is flagged
  out-of-domain, and the model is allowed to REFUSE ("insufficient evidence").
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.impute import SimpleImputer
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

SEED = 42


class BootstrapEnsemble:
    def __init__(self, base_model, n_estimators: int = 25, seed: int = SEED):
        self.base_model = base_model
        self.n_estimators = n_estimators
        self.seed = seed
        self.models_: list = []

    def fit(self, X, y):
        X = pd.DataFrame(X).reset_index(drop=True)
        y = pd.Series(y).reset_index(drop=True)
        rng = np.random.default_rng(self.seed)
        n = len(y)
        self.models_ = []
        for _ in range(self.n_estimators):
            b = rng.choice(np.arange(n), size=n, replace=True)
            m = clone(self.base_model)
            m.fit(X.iloc[b], y.iloc[b])
            self.models_.append(m)
        return self

    def predict(self, X):
        P = np.column_stack([m.predict(X) for m in self.models_])
        return P.mean(axis=1), P.std(axis=1)


class ApplicabilityDomain:
    def __init__(self, k: int = 5, percentile: float = 95.0):
        self.k = k
        self.percentile = percentile

    def fit(self, X):
        self.imp_ = SimpleImputer(strategy="median").fit(X)
        self.scaler_ = StandardScaler().fit(self.imp_.transform(X))
        Z = self.scaler_.transform(self.imp_.transform(X))
        self.nn_ = NearestNeighbors(n_neighbors=self.k + 1).fit(Z)
        d, _ = self.nn_.kneighbors(Z)
        self.threshold_ = float(np.percentile(d[:, 1:].mean(axis=1), self.percentile))
        return self

    def distance(self, X):
        Z = self.scaler_.transform(self.imp_.transform(X))
        d, _ = self.nn_.kneighbors(Z)
        return d[:, : self.k].mean(axis=1)

    def in_domain(self, X):
        return self.distance(X) <= self.threshold_
