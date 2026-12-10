# Phase 1 — Data Acquisition & First-Look EDA

Date: 2026-12-10 · All numbers below are from the **actually downloaded** files (checksummed in
`data/manifests/`). Nothing here is estimated.

## Datasets acquired (official sources, CC BY 4.0 confirmed via Zenodo API)

| Dataset | File | Rows × Cols | SHA-256 (short) | Independent studies |
|---|---|---|---|---|
| LNP Atlas | LNP_Atlas_DB_202509_v1.csv | 1,092 × 28 | 624ba842… | **62 DOIs** |
| LNPDB | LNPDB.csv | 19,797 × 66 | 3493f273… | **42 PMIDs** |
| AGILE (finetune) | finetuning_set_smiles_plus_features.csv | 1,200 × 816 | cd6f0c31… | 1 source (HeLa+RAW potency) |

**Independence warning confirmed:** 19,797 LNPDB rows derive from only **42 publications**; 1,092
Atlas rows from **62**. Effective sample size is governed by study count. All validation MUST be
study-grouped (grouping keys exist: Atlas `paper_doi`, LNPDB `Publication_PMID`).

## Data quality (completeness of key fields)

**LNP Atlas (n=1,092):** particle_size 96%, PDI 68%, EE 59%, **zeta 30% (sparse)**,
ionizable_lipid_smiles 86%. Cell/organ info only as **free-text** `bioactivity_profile`
(e.g. "cell_line: HeLa, C2C12; animal_model: C57BL/6 mice; ..."), not a structured column.
`target_type` = cargo (mRNA 678, siRNA 178, DNA 135, …), **not** organ.

**LNPDB (n=19,797):** IL_SMILES 100%, Experiment_value 97%, Model_target 99%, RDKit-style
descriptors (MolWt, LogP, TPSA, HBD/HBA, rings, …) 100%. **Structured `Model`, `Model_type`,
`Model_target` columns present** — the most modelling-ready corpus.

**AGILE (n=1,200):** unique SMILES, targets `expt_Hela` (mean 4.85) and `expt_Raw` (mean 2.18)
log-scale potency + 814 precomputed molecular descriptors.

## Cardiac-evidence audit (the central-claim check) — CORRECTED FINDING

My first automated term-scan reported "no cardiac hits"; a direct `value_counts` on
`Model_target` **corrected this**. Authoritative result:

- LNPDB `Model_target` includes **`heart` = 96 rows**, plus lung/liver/spleen/kidney/muscle/etc.
- **All 96 heart rows come from a single study: PMID 38424061**, all `in_vivo`, `Mouse_B6`.
- That study is a **DNA-barcoded pooled biodistribution screen** (IV; `Experiment_method=uptake`;
  `Cargo_type=DNA_barcode`): the same particles are read out across organs simultaneously.
- Pairing exists at the **ionizable-lipid composition level**: **63 unique compositions**, of which
  **62 have paired heart + liver (and other-organ) uptake** values.
- `Experiment_value` is a **normalized enrichment score** (centered near 0, both signs), so a
  selectivity index can use a **score difference** (heart − mean(other organs)), avoiding the
  divide-by-near-zero problem the brief warned about with raw ratios.

### Exploratory selectivity (hypothesis-generating ONLY)
`heart_selectivity = score(heart) − mean(score(liver,lung,spleen,kidney))`, computed on the 62
paired compositions, ranges **−1.82 to +1.38**. Top candidates are a tail-variant series on a
shared DOPE / Cholesterol / DMPE-PEG2000 / 35 mol% IL backbone.

### What this does and does NOT support
- ✅ Enough for a transparent **exploratory, single-study** cardiac-vs-other-organ analysis (Task 2).
- ❌ **Not** cross-study generalizable (n_studies = 1). ❌ Mouse in-vivo, not human. ❌ Barcode
  *biodistribution uptake*, not functional RNA delivery/expression in cardiomyocytes. ❌ One
  chemistry library, narrow composition space. ❌ No non-cardiac *cell-type* control (organ, not
  cell-resolved). **No cardiac-selectivity predictor can be validated from this alone.**

## Implications for modelling plan
1. **Primary (Task 1):** regress physicochemical + delivery endpoints on structure+formulation using
   LNPDB (best completeness) with study-grouped / leave-one-study-out CV; external-test on Atlas/AGILE
   after harmonisation. Zeta in Atlas too sparse (30%) to be a reliable target there.
2. **Cardiac (Task 2):** treat PMID 38424061 as a **held-out exploratory case study**; report the
   selectivity index with all caveats; use it to specify the wet-lab validation needed. Never merge
   into Task 1 as a trained "cardiac-selective predictor."
