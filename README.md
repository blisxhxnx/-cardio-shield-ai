# CARDIO-SHIELD AI

**An AI-Driven Multi-Objective Framework for the Discovery and Prioritisation of
Lipid Nanoparticle Formulations for Therapeutic RNA Delivery — with a Cardiac-Selectivity
Research Track.**

> **Status: PHASE 0 (Research & Feasibility Audit) — in progress.**
> No model has been trained yet. No scientific performance is claimed yet.
> See [`PROGRESS.md`](PROGRESS.md) for the live state and [`research/novelty/GO_NO_GO.md`](research/novelty/GO_NO_GO.md) for the current decision.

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

## Reproduction (planned)

```bash
python scripts/run_full_pipeline.py
```

This entry point is scaffolded but **not yet functional** — it will be wired up in Phase 1+.
It must never silently substitute synthetic data for a failed download.

## Environment

Target: Python 3.11, runs on an ordinary research laptop; GPU optional. See `requirements.txt`.
