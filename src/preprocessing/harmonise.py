"""Harmonisation / modelling-frame construction for CARDIO-SHIELD.

LNPDB is stored in LONG format: each row is one (formulation, Experiment_method)
measurement. This module builds a clean modelling frame for a chosen endpoint,
with a feature matrix, target vector, and a study-grouping key.

No data is fabricated. Missing features are left as NaN here; imputation happens
*inside* the model pipeline (fit on training folds only) to avoid leakage.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
LNPDB_CSV = ROOT / "data/raw/lnpdb/LNPDB.csv"

# 14 precomputed molecular descriptors shipped with LNPDB
DESCRIPTORS = [
    "Molecular.Weight", "LogP", "Topological.Polar.Surface.Area",
    "Hydrogen.Bond.Donors", "Hydrogen.Bond.Acceptors", "Rotatable.Bonds",
    "Rings", "Aromatic.Rings", "Heavy.Atoms", "van.der.Waals.Molecular.Volume",
    "Molar.Refractivity", "Fraction.sp3.Carbons", "sp3.Carbons", "Nitrogen.Count",
]
STRUCT_FLAGS = ["has_ester", "has_carbonate", "has_disulfide"]
FORMULATION = [
    "IL_molratio", "HL_molratio", "CHL_molratio", "PEG_molratio",
    "IL_to_nucleicacid_massratio", "IL_to_nucleicacid_chargeratio",
    "Dose_ug_nucleicacid",
]
GROUP_COL = "Publication_PMID"
SMILES_COL = "IL_SMILES"


@dataclass
class ModellingFrame:
    X: pd.DataFrame
    y: pd.Series
    groups: pd.Series
    smiles: pd.Series
    feature_names: list[str]
    endpoint: str

    def __repr__(self) -> str:  # pragma: no cover
        return (f"ModellingFrame(endpoint={self.endpoint!r}, n={len(self.y)}, "
                f"n_features={len(self.feature_names)}, "
                f"n_studies={self.groups.nunique()})")


def load_lnpdb() -> pd.DataFrame:
    if not LNPDB_CSV.exists():
        raise FileNotFoundError(
            f"LNPDB not found at {LNPDB_CSV}. Run scripts/download_datasets.py / "
            f"scripts/inspect_raw.py first. Do NOT substitute synthetic data.")
    return pd.read_csv(LNPDB_CSV, low_memory=False)


def build_frame(
    endpoint: str = "luminescence_normalized",
    feature_sets: tuple[str, ...] = ("descriptors", "struct_flags", "formulation"),
    min_group_size: int = 20,
    df: pd.DataFrame | None = None,
) -> ModellingFrame:
    """Return a ModellingFrame for one Experiment_method endpoint.

    feature_sets selects which blocks to include (used by ablation studies).
    Studies (PMIDs) with < min_group_size rows are dropped so grouped CV is stable.
    """
    df = load_lnpdb() if df is None else df
    sub = df[df["Experiment_method"] == endpoint].copy()
    if sub.empty:
        raise ValueError(f"No rows for endpoint {endpoint!r}.")

    feats: list[str] = []
    if "descriptors" in feature_sets:
        feats += DESCRIPTORS
    if "struct_flags" in feature_sets:
        feats += STRUCT_FLAGS
    if "formulation" in feature_sets:
        feats += FORMULATION
    feats = [c for c in feats if c in sub.columns]

    sub["_y"] = pd.to_numeric(sub["Experiment_value"], errors="coerce")
    sub = sub.dropna(subset=["_y", GROUP_COL])
    for c in feats:
        sub[c] = pd.to_numeric(sub[c], errors="coerce")
    # require at least one feature present
    sub = sub[sub[feats].notna().any(axis=1)]

    # drop tiny studies for stable grouping
    vc = sub[GROUP_COL].value_counts()
    keep = vc[vc >= min_group_size].index
    sub = sub[sub[GROUP_COL].isin(keep)]

    return ModellingFrame(
        X=sub[feats].reset_index(drop=True),
        y=sub["_y"].reset_index(drop=True),
        groups=sub[GROUP_COL].reset_index(drop=True).astype("int64"),
        smiles=sub.get(SMILES_COL, pd.Series([None] * len(sub))).reset_index(drop=True),
        feature_names=feats,
        endpoint=endpoint,
    )
