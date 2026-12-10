# Cross-Study Generalisation of Machine-Learning Models for Lipid-Nanoparticle RNA Delivery, with a Transparent Cardiac-Selectivity Evidence Audit

**DRAFT — computational results only. No wet-lab validation performed.**
Placeholders in `{{double braces}}` are auto-filled from `experiments/results/` by
`scripts/fill_manuscript.py`. Items marked `[PI]` require author confirmation.

Authors: `[PI]` · Affiliations: `[PI]` · Corresponding: `[PI]`

## Abstract
Lipid nanoparticles (LNPs) are the leading non-viral vehicle for therapeutic RNA, yet machine-
learning (ML) models that predict LNP delivery are typically evaluated with random data splits
that ignore the strong clustering of public data by originating study. Using three open datasets
(LNPDB, LNP Atlas, AGILE), we build leakage-aware models of a normalized delivery endpoint and
quantify the gap between random-split and study-grouped / leave-one-study-out (LOSO) performance.
We find that the highest random-split R² (0.25, xgboost) collapses to a NEGATIVE study-grouped R² (-0.19); no model outperforms a mean-predicting baseline (dummy grouped R²=0.00) under study-grouped validation, so the features do not generalise across studies. We add a calibrated uncertainty + applicability-domain layer that lets
the model abstain on out-of-distribution inputs. Separately, we perform a transparent audit of
whether open data can support *cardiac-selective* delivery claims: only a single study
(organ-level, mouse, biodistribution uptake) contains paired cardiac/non-cardiac measurements, so
cardiac selectivity is reported as a hypothesis with a pre-registered wet-lab validation plan, not
a demonstrated result.

## Keywords
lipid nanoparticle; mRNA delivery; machine learning; generalisation; study-grouped validation;
applicability domain; cardiac targeting; reproducibility.

## 1. Introduction
RNA-LNP therapeutics motivate predictive models of formulation→performance. Prior ML-for-LNP work
(AGILE; interpretable extrahepatic-targeting models; transfection-prediction benchmarks)
demonstrates feasibility but is commonly validated on random splits. Reviews note that public LNP
ML rests on small, heterogeneous, study-clustered data and generalises poorly. We address the
*generalisation* and *trustworthiness* gaps directly, and we treat the popular "cardiac-selective"
framing with explicit evidence standards.

## 2. Related work & 3. Research gap
See `research/novelty/literature_review.csv`, `novelty_matrix.md`, `research_gap.md`.
Closest prior art: AGILE (ML LNP screening, non-cardiac), extrahepatic-targeting interpretable ML
(organ targeting, preprint), and cross-study generalisability analyses. Our delta: an explicit
cross-database, study-grouped/LOSO generalisation benchmark + abstaining uncertainty + an honest
cardiac-evidence audit.

## 4. Materials and methods
### 4.1 Datasets
LNPDB (19,797 rows / 42 studies; CC BY 4.0), LNP Atlas (1,092 / 62; CC BY 4.0), AGILE (1,200
lipids; CC BY 4.0). Checksums in `data/manifests/`. Primary endpoint: LNPDB
`luminescence_normalized` (n=14292, 30 studies), a per-study normalized delivery readout.
### 4.2 Features
14 precomputed physicochemical descriptors of the ionizable lipid + binary structural flags
(ester/carbonate/disulfide) + formulation molar ratios and nucleic-acid ratios/dose. Optional
Morgan fingerprints via RDKit (ablation).
### 4.3 Models
Ridge, Random Forest, Extra Trees, XGBoost, LightGBM, (MLP/SVR for small endpoints), and a
mean-predicting Dummy baseline. Leakage-safe pipelines (median impute → scale → estimator);
imputation/scaling fit on training folds only.
### 4.4 Validation
Random 5-fold (optimistic upper bound), GroupKFold by study, and Leave-One-Study-Out. Metrics:
MAE, RMSE, R², Spearman, Pearson, with 95% bootstrap CIs. Uncertainty: 20-member bootstrap
ensemble (mean ± std); applicability domain via k-NN distance in standardized feature space (95th
percentile threshold → abstention).

## 5. Results
**Table 1** (`reports/tables/table1_baselines.csv`): per-model R² by scheme.
Headline generalisation gap: extra_trees: random 0.21 / grouped -0.15 / loso -0.09; lightgbm: random 0.25 / grouped -0.22 / loso -0.12; random_forest: random 0.21 / grouped -0.16 / loso -0.12; ridge: random 0.04 / grouped -0.09 / loso -0.02; xgboost: random 0.25 / grouped -0.19 / loso -0.13
Best study-grouped model: xgboost (highest random-split R²) (grouped R² = -0.190,
95% CI [-0.209, -0.171]); its random-split R² = 0.251 — illustrating the
optimism of random splits. See `reports/figures/fig1_generalisation_gap.png`,
`fig2_parity_best_grouped.png`.

## 6. Ablation studies
**Table 2** (`reports/tables/table2_ablation.csv`): contribution of descriptor / structural /
formulation blocks under grouped CV. The best block combination under grouped CV was 'struct_flags' (R²=-0.012); see Table 2 for each block's marginal contribution.

## 7. Explainability
Permutation importance on held-out studies (`experiments/results/permutation_importance.csv`,
`fig_permutation_importance.png`) + SHAP summary. Top associated features: Rotatable.Bonds, HL_molratio, Nitrogen.Count, LogP, sp3.Carbons.
Interpretation is associational, not causal.

## 8. Cardiac-selectivity evidence audit
Open data contain paired cardiac/non-cardiac delivery for exactly **one** study (PMID 38424061;
mouse; DNA-barcode biodistribution uptake; organ-level). Exploratory heart-selectivity scores
(`experiments/results/cardiac_selectivity_exploratory.csv`) span -1.82 to 1.38 across 62
compositions. These are hypothesis-generating only (see §9). Wet-lab validation plan:
`research/protocols/wet_lab_validation_plan.md`.

## 9. Discussion & 10. Limitations
Study-clustering, endpoint heterogeneity, organ- (not cell-) level cardiac data, mouse-not-human,
uptake-not-function, narrow chemistry. No clinical claims. The model can and does abstain OOD.

## 11. Conclusion
Honest cross-study LNP delivery modelling with calibrated abstention, and a transparent statement
of what open data can and cannot support for cardiac selectivity.

## Data availability
LNPDB (10.1038/s41467-026-68818-1), LNP Atlas (10.5281/zenodo.17243732), AGILE
(10.5281/zenodo.21422889). All CC BY 4.0. Checksums in `data/manifests/`.

## Code availability
This repository. One-command reproduction: `python scripts/run_full_pipeline.py`.

## Funding / Conflicts / Author contributions / Ethics
`[PI]` — to be completed by authors. No fabricated entries.

## References
To be compiled and DOI-verified from `research/novelty/literature_review.csv` (every citation must
be checked against the primary source before submission). No reference is invented.
