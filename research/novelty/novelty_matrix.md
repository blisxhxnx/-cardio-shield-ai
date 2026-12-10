# Novelty Matrix — CARDIO-SHIELD AI

Date: 2026-12-10 · Level: web-search survey (full-text verification pending in Phase 1).
Citations refer to rows in [`literature_review.csv`](literature_review.csv).

## Mandatory novelty questions (Section 2 of the brief)

| # | Question | Answer | Evidence | Implication for us |
|---|---|---|---|---|
| 1 | Has someone built an AI model for LNP formulation optimisation? | **Yes** | AGILE (L03), TransMA (L06), benchmarking (L08) | Generic "ML optimises LNP" is **not novel** |
| 2 | Has someone predicted LNP cellular uptake / transfection? | **Yes** | AGILE (L03, HeLa/RAW264.7) | Prediction per se is **not novel** |
| 3 | Has someone optimised LNPs for cardiomyocytes with ML? | **No ML dataset found** | Only wet-lab cardiac LNP (L11); no open ML cardiac data | **Open space, but blocked by data** |
| 4 | Has someone used ML to predict cardiac-specific delivery? | **No (not found)** | — | Cannot be done now with open data |
| 5 | Has someone combined molecular structure + formulation + cell-specific delivery? | **Partially** | AGILE (structure+formulation+2 cell lines); extrahepatic ML (L04) | Combination exists for non-cardiac cells |
| 6 | Multi-objective optimisation of cardiac-targeted LNPs? | **No (not found)** | — | Blocked by lack of cardiac endpoints |
| 7 | Predicted cardiac vs non-cardiac delivery? | **No (not found)** | nanoPRISM (L12) does cancer lines only | No paired cardiac/control uptake data public |
| 8 | Combined cardiac cell-state info with nanoparticle design? | **No (not found)** | — | Future direction only |
| 9 | Closest existing paper? | **AGILE (L03)** for ML-for-LNP; **extrahepatic interpretable ML (L04)** for organ-targeting interpretability; **MDPI generalizability (L09)** for cross-study validation | — | These define what we must exceed |
| 10 | What exactly would our contribution add? | See below | — | — |

## Where the field already is (so we do NOT claim these as novel)
- End-to-end ML prediction of LNP transfection from structure+formulation — **done** (AGILE).
- Explainable/SHAP analysis of what drives (extrahepatic) targeting — **done as a preprint** (L04).
- Observation that LNP ML models generalise poorly across studies — **published** (L09, L10).

## Candidate contributions that remain defensible
Ranked by how safely they survive the "different-NN-is-not-novelty" test:

1. **Cross-database external validation (Atlas ↔ LNPDB ↔ AGILE).** No prior work trains on one
   open LNP database and tests on an *independent* one with harmonised endpoints. This is a
   genuine generalisation result, not a new architecture. **(Strong, data-supported.)**
2. **Leakage-aware, study-grouped + leave-one-study-out benchmark** across the harmonised
   corpus, quantifying the generalisation gap that L09/L10 assert. **(Strong.)**
3. **Honest uncertainty + applicability-domain layer** that refuses out-of-domain predictions —
   a required feature here, under-implemented elsewhere. **(Moderate–strong.)**
4. **Explicit cardiac-evidence gap analysis**: a transparent, reproducible demonstration of
   *what cannot yet be concluded* about cardiac selectivity, plus a pre-registered wet-lab plan
   to generate the missing paired data. This is a methodological/meta contribution, honestly framed.
   **(Novel as framing; not a cardiac result.)**

## Verdict
The project is **not** "first-of-its-kind cardiac-selective LNP AI." That claim is unsupported.
A **defensible** contribution exists in rigorous cross-dataset generalisation + uncertainty +
the cardiac-evidence gap analysis. See [`GO_NO_GO.md`](GO_NO_GO.md).
