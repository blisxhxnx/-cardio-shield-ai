"""CARDIO-SHIELD AI — research interface (Streamlit).

Functional, not decorative. Every prediction is labelled a prediction; out-of-domain
inputs are flagged; cardiac claims are shown with their evidence level. No clinical use.

Run:  streamlit run app/frontend/streamlit_app.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

MODEL = ROOT / "models/luminescence_model.joblib"
RAW = ROOT / "data/raw/lnpdb/LNPDB.csv"
RESULTS = ROOT / "experiments/results"
FIGS = ROOT / "reports/figures"

st.set_page_config(page_title="CARDIO-SHIELD AI", layout="wide")
st.title("CARDIO-SHIELD AI")
st.caption("Open-data LNP delivery modelling + a clearly-labelled single-study cardiac "
           "exploration. Research tool — predictions are estimates, NOT clinical advice.")

tab = st.sidebar.radio("Section", [
    "Dashboard", "Formulation analysis", "Cardiac evidence",
    "Explainability", "Limitations"])


@st.cache_resource(show_spinner=False)
def load_bundle():
    """Load the model bundle; build it on first launch if missing (cloud-friendly).

    The .joblib bundle and raw data are git-ignored (regenerable), so on a fresh
    deployment we download the open datasets and train once, then cache.
    """
    import joblib
    if MODEL.exists():
        return joblib.load(MODEL)
    with st.status("First launch: preparing model (downloads open data + trains once)...",
                   expanded=True) as status:
        try:
            if not RAW.exists():
                st.write("Downloading datasets (LNPDB / LNP Atlas / AGILE, CC BY 4.0)...")
                import download_datasets
                if download_datasets.main() != 0:
                    status.update(label="Dataset download failed.", state="error")
                    return None
            st.write("Training model bundle (bootstrap XGBoost ensemble)...")
            import train_final_model
            train_final_model.main()
            status.update(label="Model ready.", state="complete")
        except Exception as e:  # noqa: BLE001
            status.update(label=f"Bootstrap failed: {e}", state="error")
            return None
    return joblib.load(MODEL) if MODEL.exists() else None


@st.cache_data
def load_csv(p: Path):
    return pd.read_csv(p) if p.exists() else None


# ----------------------------------------------------------------- Dashboard
if tab == "Dashboard":
    st.header("Dataset coverage & model status")
    c1, c2, c3 = st.columns(3)
    c1.metric("LNPDB formulations", "19,797", "42 studies")
    c2.metric("LNP Atlas formulations", "1,092", "62 studies")
    c3.metric("AGILE ionizable lipids", "1,200", "HeLa+RAW")
    st.info("Effective sample size is governed by STUDY count, not row count. "
            "All validation is study-grouped.")
    res = load_csv(RESULTS / "baseline_results.csv")
    if res is not None:
        st.subheader("Validation results (out-of-fold R²)")
        piv = res.pivot_table(index="model", columns="scheme", values="r2").round(3)
        st.dataframe(piv)
        st.caption("Random-split R² is an optimistic UPPER BOUND; study-grouped / LOSO "
                   "reflect generalisation to new studies.")
    else:
        st.warning("Baseline results not found — run experiments/baselines/run_baselines.py.")

# ------------------------------------------------------ Formulation analysis
elif tab == "Formulation analysis":
    st.header("Predict normalized delivery (luminescence) — ESTIMATE with uncertainty")
    bundle = load_bundle()
    if bundle is None:
        st.error("Could not prepare the model (data download or training failed). "
                 "Check logs; locally run `python -I scripts/run_full_pipeline.py`.")
    else:
        feats = bundle["feature_names"]
        med = bundle["feature_medians"]
        st.write("Enter ionizable-lipid descriptors + formulation ratios "
                 "(defaults = training medians):")
        cols = st.columns(3)
        vals = {}
        for i, f in enumerate(feats):
            default = float(med.get(f, 0.0))
            vals[f] = cols[i % 3].number_input(f, value=round(default, 4), format="%.4f")
        if st.button("Predict"):
            X = pd.DataFrame([vals])[feats]
            mean, std = bundle["ensemble"].predict(X)
            in_dom = bool(bundle["applicability_domain"].in_domain(X)[0])
            st.metric("Predicted normalized luminescence", f"{mean[0]:.3f}",
                      f"± {1.96*std[0]:.3f} (95%)")
            if in_dom:
                st.success("Input is WITHIN the training applicability domain.")
            else:
                st.error("OUT-OF-DOMAIN input — 'insufficient evidence for a reliable "
                         "prediction'. Treat the estimate as unreliable.")
            st.caption("Prediction (not a measurement). Endpoint is a per-study normalized "
                       "value; compare relatively, not as an absolute potency.")

# ------------------------------------------------------------ Cardiac evidence
elif tab == "Cardiac evidence":
    st.header("Cardiac selectivity — EXPLORATORY, single study")
    st.error("Evidence level: ONE study (PMID 38424061), mouse in-vivo, DNA-barcode "
             "biodistribution UPTAKE, ORGAN-level (not cardiomyocyte). "
             "Hypothesis-generating only — NOT a validated cardiac-selective result.")
    caveats = RESULTS / "cardiac_caveats.txt"
    if caveats.exists():
        st.code(caveats.read_text(encoding="utf-8"))
    card = load_csv(RESULTS / "cardiac_selectivity_exploratory.csv")
    if card is not None:
        st.subheader("Heart-selectivity ranking (score difference)")
        st.dataframe(card.head(20))
    fig = FIGS / "fig3_cardiac_selectivity_exploratory.png"
    if fig.exists():
        st.image(str(fig))

# ------------------------------------------------------------- Explainability
elif tab == "Explainability":
    st.header("What the model associates with delivery (NOT causation)")
    for name in ["fig1_generalisation_gap.png", "fig2_parity_best_grouped.png",
                 "fig_permutation_importance.png"]:
        p = FIGS / name
        if p.exists():
            st.image(str(p))
    imp = load_csv(RESULTS / "permutation_importance.csv")
    if imp is not None:
        st.dataframe(imp.head(20))

# ---------------------------------------------------------------- Limitations
elif tab == "Limitations":
    st.header("Research limitations (read before trusting anything here)")
    st.markdown((ROOT / "reports/technical/phase1_eda_summary.md").read_text(encoding="utf-8")
                if (ROOT / "reports/technical/phase1_eda_summary.md").exists()
                else "See research/novelty/GO_NO_GO.md")
