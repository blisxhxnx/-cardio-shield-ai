# CARDIO-SHIELD AI

**An AI-Driven Multi-Objective Framework for the Discovery and Prioritisation of
Lipid Nanoparticle Formulations for Therapeutic RNA Delivery — with a Cardiac-Selectivity
Research Track.**

> **Status: Phases 0–10 complete (computational). No wet-lab validation performed.**
> See [`PROGRESS.md`](PROGRESS.md) for the full status and [`research/novelty/GO_NO_GO.md`](research/novelty/GO_NO_GO.md) for the decision.
>
> **Headline result (honest):** models of LNP delivery reach positive **random-split** R²
> (XGBoost 0.25) but **negative study-grouped / leave-one-study-out** R² (−0.09 to −0.22) —
> they do **not** generalise to unseen studies; the random-split score is a study-cluster
> leakage artifact. Reported as a negative result, not hidden. Figures in `reports/figures/`.

---

## What this project is

A reproducible computational research framework that uses machine learning to relate
lipid nanoparticle (LNP) **formulation + ionizable-lipid structure** to **measured
physicochemical and delivery performance**, built entirely on **open, downloadable
datasets**.

## What this project is *not* (yet)

- It is **not** a demonstrated cardiac-selective delivery system. As of Phase 0, **no
  open dataset measures nanoparticle uptake in cardiomyocytes against non-cardiac
  controls**. Cardiac selectivity is therefore carried as a **prospective hypothesis and
  wet-lab validation plan**, not a result. See the research-gap and GO/NO-GO documents.
- It makes **no clinical claims** and recommends **no human use**.

## Scientific integrity rules (binding on all work here)

1. No fabricated data, results, p-values, citations, or DOIs.
2. Synthetic data is for software testing **only** and is never used in performance claims.
3. Predictions are always labelled as predictions, never as experimental measurements.
4. Cardiac selectivity is not claimed without direct paired cardiac/non-cardiac evidence.
5. Negative results and failures are reported, not hidden.
6. Every citation and DOI in this repo must be verified against the primary source before
   it is used in the manuscript (Phase 1 full-text retrieval).

## Repository layout

See the directory tree created under this root. Key entry points:

- `research/novelty/` — literature review, novelty matrix, patent landscape, research gap, GO/NO-GO.
- `data/` — dataset inventory, sources, data dictionary, licences.
- `src/` — pipeline modules (ingestion → preprocessing → chemistry → features → models → validation → uncertainty → optimisation → explainability → reporting).
- `experiments/`, `reports/`, `app/`, `tests/`, `scripts/`.

## Quickstart

```bash
pip install -r requirements.txt
python -I scripts/download_datasets.py      # fetch LNPDB / LNP Atlas / AGILE (official, CC BY 4.0)
python -I scripts/inspect_raw.py            # checksum + inspect (writes data/manifests/)
python -I scripts/run_full_pipeline.py      # baselines -> ablation -> explainability -> cardiac -> model -> manuscript
pytest -q                                   # 9 tests
streamlit run app/frontend/streamlit_app.py # research UI
```

`download_datasets.py` fetches the three CSVs from their official URLs (CC BY 4.0) into
`data/raw/<dataset>/` and writes SHA-256 manifests. `run_full_pipeline.py` runs the real pipeline
and **stops with an error** if the raw data is missing — it never substitutes synthetic data.

## Key outputs
- `experiments/results/` — `baseline_results.csv`, `ablation_results.csv`, `permutation_importance.csv`, `cardiac_selectivity_exploratory.csv`
- `reports/figures/` — generalisation gap, parity, cardiac selectivity, permutation importance, SHAP
- `reports/manuscript/manuscript_draft.md` — auto-filled from results (template: `manuscript_template.md`)
- `models/luminescence_model.joblib` — deployable bootstrap-ensemble + applicability-domain bundle

## Deploy (Streamlit Community Cloud)

The app is cloud-ready: on first launch it auto-downloads the open datasets and trains the
model bundle (both are git-ignored / regenerable), then caches them.

1. Push to GitHub (done).
2. Go to **share.streamlit.io** → *New app* → pick this repo + branch `main`.
3. **Main file path:** leave the default — Streamlit auto-detects the root `streamlit_app.py`
   (it launches `app/frontend/streamlit_app.py` for you, so no custom path is needed).
4. **Advanced settings → Python version:** `3.11`.
5. Deploy. First load takes ~1–2 min (one-time data download + model training); later loads are cached.

Locally: `streamlit run app/frontend/streamlit_app.py`.

## Environment

Target: Python 3.11, runs on an ordinary research laptop; GPU optional. See `requirements.txt`.
