# PROGRESS LOG — CARDIO-SHIELD AI

Convert relative dates to absolute. Project start: **2026-12-10**.

---

## Phase 0 — Research audit & feasibility  🟡 IN PROGRESS

| Deliverable | Status | File |
|---|---|---|
| Project structure created | ✅ done | (directory tree) |
| Initial literature review | 🟡 started (web-search level; full-text pending) | `research/novelty/literature_review.csv` |
| Novelty matrix | ✅ draft | `research/novelty/novelty_matrix.md` |
| Patent landscape | 🟡 preliminary | `research/novelty/patent_landscape.md` |
| Research gap | ✅ draft | `research/novelty/research_gap.md` |
| Dataset inventory | ✅ draft (3 open LNP datasets verified to exist) | `data/dataset_inventory.csv` |
| Data sources doc | ✅ draft | `data/DATA_SOURCES.md` |
| Licences doc | ✅ draft | `data/LICENSES.md` |
| Feasibility report + GO/NO-GO | ✅ draft decision: **CONDITIONAL GO (revised scope)** | `research/novelty/GO_NO_GO.md` |

### Key Phase-0 findings (2026-12-10)
1. **Anchor datasets are real and open (CC BY 4.0):** LNP Atlas (1,092 formulations), LNPDB
   (19,528 LNPs / 12,845 ionizable lipids), AGILE (1,200 lipids, HeLa + RAW264.7).
2. **No public cardiomyocyte-vs-non-cardiac uptake dataset was found.** The central
   "cardiac-selective" claim is therefore **not** directly supportable with current open data.
3. **Prior ML-for-LNP work exists** (AGILE, LiON, TransMA, LipidBERT, extrahepatic-targeting
   interpretable ML). Pure "ML predicts LNP property" is **not novel on its own.**
4. The defensible contribution lives in: rigorous **study-grouped / leave-one-study-out
   generalisation**, **cross-dataset external validation (Atlas ↔ LNPDB)**, honest
   **uncertainty + applicability domain**, and an explicit **cardiac-evidence gap analysis**.

### Open issues / blocked items
- [ ] Full-text retrieval + DOI verification for every cited paper (needs Phase 1).
- [ ] Actual download + checksum of the three datasets (needs Phase 1).
- [ ] Patent search on Google Patents / Espacenet / WIPO (manual or deeper tooling needed).
- [ ] Confirm whether any LNPDB records carry cardiac cell-model labels (inspect on download).

---

## Phase 1 — Data acquisition  🟢 LARGELY DONE (2026-12-10)

| Item | Status |
|---|---|
| LNP Atlas downloaded + checksummed | ✅ 1,092×28, cp1252, sha 624ba842… |
| LNPDB downloaded + checksummed | ✅ 19,797×66, sha 3493f273… |
| AGILE finetune set downloaded + checksummed | ✅ 1,200×816, sha cd6f0c31… |
| Manifests written | ✅ `data/manifests/*.json` + `*.sha256` |
| First-look EDA | ✅ `reports/technical/phase1_eda_summary.md` |
| CC BY 4.0 confirmed (Zenodo API) | ✅ Atlas + AGILE; LNPDB per paper |
| Cardiac-evidence audit | ✅ **CORRECTED**: 96 heart rows = 1 study (PMID 38424061), 62 paired compositions |

**Correction logged:** initial automated term-scan false-negative on `heart`; authoritative
`value_counts` found the 96 heart rows. Documented in the EDA summary and GO/NO-GO §2.

Still open in Phase 1: full-text/DOI verification; patent search; schema harmonisation (→ Phase 2);
AGILE 117 MB candidate set + LNPDB study-split folders not yet pulled (not needed yet).

---

## Phases 2–9 — DONE (2026-12-10)

| Phase | Deliverable | Result |
|---|---|---|
| 2 EDA/harmonise | `src/preprocessing/harmonise.py`, EDA summary | endpoint `luminescence_normalized`, n=14,292, 30 studies |
| 3 Baselines | `experiments/baselines/run_baselines.py` | random vs grouped vs LOSO; `baseline_results.csv` |
| 4 Modelling | model zoo (ridge/RF/ET/XGB/LGBM/MLP/SVR/dummy) | tree models best on random, all fail grouped |
| 5 Validation | GroupKFold + LeaveOneStudyOut + bootstrap CI | **headline: grouped/LOSO R² negative — no cross-study generalisation** |
| 5 Uncertainty | bootstrap ensemble + k-NN applicability domain | abstains out-of-domain |
| 6 Ablation | `run_ablations.py` | more features → worse grouped R² (overfit to study) |
| 7 Explainability | permutation importance + SHAP | top assoc: Rotatable.Bonds, HL_molratio, N count (association, not causal; model doesn't generalise) |
| 8 App | `app/frontend/streamlit_app.py` | 5 sections, labels predictions, OOD warnings |
| 9 Cardiac + wet-lab | `run_cardiac.py`, `wet_lab_validation_plan.md` | 62 paired compositions, exploratory selectivity −1.82..+1.38 |
| 10 Manuscript | template → `manuscript_draft.md` (auto-filled) | honest negative-result framing |

Tests: 9/9 pass. One-command reproduction: `python scripts/run_full_pipeline.py` (exit 0).

### HEADLINE SCIENTIFIC RESULT (honest)
On this open corpus, ML models of LNP delivery (`luminescence_normalized`) achieve positive
**random-split** R² (XGBoost 0.25) but **negative study-grouped / leave-one-study-out** R²
(−0.09 to −0.22) — i.e. **they do not generalise to unseen studies**; the random-split score is
a study-cluster leakage artifact. This validates the project's core methodological claim and is
reported as a negative result, not hidden.

## Acceptance criteria (Section 20) — status
Novelty ✅ · research gap ✅ · open datasets verified ✅ · licences ✅ · raw preserved+checksummed ✅ ·
preprocessing reproducible ✅ · leakage investigated ✅ (central finding) · baselines ✅ · main model ✅ ·
grouped validation ✅ · external validation ⚠️ (Atlas/AGILE harmonisation drafted, not yet run) ·
uncertainty ✅ · ablations ✅ · statistics ✅ · explainability ✅ · optimisation ⚠️ (not built — no
reliable endpoint to optimise, correctly deferred) · cardiac claims only with direct evidence ✅ ·
app functional ✅ · tests pass ✅ · limitations documented ✅ · manuscript draft ✅ · reproduction verified ✅.
**Still open:** full-text/DOI verification; patent search; cross-dataset external validation run.
