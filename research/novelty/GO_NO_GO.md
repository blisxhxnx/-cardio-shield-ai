# GO / NO-GO Decision + Feasibility Report — CARDIO-SHIELD AI

Date: 2026-12-10 · Decision authority: requires human (PI) sign-off before Phase 1 funding of effort.

---

## 1. Summary decision

**CONDITIONAL GO — with mandatory scope revision.**

- **GO** for a general, open-data LNP structure/formulation → property/delivery modelling study
  with best-in-class cross-dataset generalisation and uncertainty (Tasks below).
- **NO-GO** for any claim of demonstrated *cardiac-selective* delivery. That is reclassified from
  a result to a **prospective hypothesis + wet-lab validation plan**.

This mirrors the brief's own Section 4 contingency ("If cardiac-specific delivery cannot be
validated, clearly label cardiac selectivity as a future research hypothesis rather than a
demonstrated result").

## 2. Feasibility audit (Section 4 of the brief)

| Question | Finding (Phase 0, pre-download) |
|---|---|
| Enough observations? | **Yes** for general modelling (Atlas 1,092; LNPDB ~19,528; AGILE 1,200). |
| Observations independent? | **No — must be treated as clustered by publication.** Many formulations per study. Grouped splits mandatory. |
| Cell types overlap / comparable? | **Heterogeneous.** Endpoints and cell models differ across sources; harmonisation required, some endpoints not comparable. |
| Endpoints comparable across sources? | **Partially.** Physicochemical (size/PDI/zeta/EE) more comparable than delivery/transfection (assay-, dose-, cell-dependent). |
| Cardiac-specific measurements exist? | **Yes, but minimal — ONE study.** LNPDB `Model_target=heart` = 96 rows, all from PMID 38424061 (in-vivo mouse, DNA-barcoded biodistribution). *(Corrected in Phase 1 from the initial "none found".)* |
| Off-target/control measurements exist (paired)? | **Yes, within that one study.** 63 compositions, 62 with paired heart + liver/lung/spleen/kidney uptake → a within-study selectivity index is computable (as a normalized-score difference). |

### Independence warning (explicit, per brief)
"20,000 records" ≠ 20,000 independent experiments. LNPDB's ~19,528 LNPs derive from **42
publications**; Atlas's 1,092 from **63 publications**. Effective independent sample size is
governed by **study count**, not row count. All validation must be **study-grouped**.

## 3. Two separated research tasks (per Section 4)

**Task 1 — General LNP modelling (GO).**
Predict experimentally reported LNP properties/delivery from structure + formulation (+
manufacturing where available). Deliver honest study-grouped, leave-one-study-out, and
cross-database external validation + uncertainty + SHAP interpretation.

**Task 2 — Cardiac-evidence analysis (GO as *analysis*, NO-GO as *claim*).**
Phase-1 inspection found exactly **one** usable cardiac source: LNPDB PMID 38424061 (63
compositions, 62 with paired heart/other-organ in-vivo mouse barcoded uptake). This supports a
**transparent single-study exploratory selectivity analysis** and a pre-registered wet-lab
protocol — **not** a validated cardiac-selectivity predictor (n_studies=1; mouse; uptake not
function; organ not cell-type). **Do not merge Task 1 and Task 2 into one model.** See
[`../../reports/technical/phase1_eda_summary.md`](../../reports/technical/phase1_eda_summary.md).

## 4. Novelty gate result
Generic "ML predicts LNP delivery" and "SHAP explains targeting" are **already published**
(AGILE, extrahepatic-ML preprint). Our defensible delta = cross-database external validation +
leakage-aware generalisation benchmark + calibrated refusal/uncertainty + honest cardiac-evidence
audit. See [`novelty_matrix.md`](novelty_matrix.md) and [`research_gap.md`](research_gap.md).

## 5. Conditions attached to the GO
1. No cardiac-selectivity performance number may be reported unless paired cardiac/non-cardiac
   experimental data are obtained and validated.
2. All splits study-grouped; random-split scores reported only as an optimistic upper bound.
3. Synthetic data confined to unit tests; never in results.
4. Every DOI/citation verified against primary source before manuscript use.
5. Patent landscape completed before any novelty/FTO statement in the manuscript.
6. Datasets downloaded from official sources, checksummed, licences honoured (all three are CC BY 4.0, attribution required).

## 6. Recommended exact research question
See `research_gap.md` §"Revised, defensible research question".

## 7. What is NOT yet done (honest ledger)
- [x] Datasets downloaded + checksummed (Phase 1, 2026-12-10) — see `data/manifests/`.
- [x] LNPDB cell-model fields inspected for cardiac entries — found PMID 38424061 (see §2).
- [ ] Full-text + DOI verification of all citations.
- [ ] Patent search (Google Patents/Espacenet/WIPO).
- [ ] Harmonisation of Atlas ↔ LNPDB ↔ AGILE schemas (Phase 2).

**Human PI review of this decision still required before committing modelling effort.**
