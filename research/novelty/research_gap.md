# Research Gap — CARDIO-SHIELD AI

Date: 2026-12-10

## The gap the brief *proposed*
"Use ML to prioritise **cardiac-selective** LNP formulations for RNA delivery."

## Why that exact gap cannot be closed with current open data
Cardiac selectivity, defined honestly, requires **paired measurements of uptake/delivery in
cardiac tissue/cells vs. appropriate non-cardiac controls** at the formulation level.

> **Phase-1 update (2026-12-10):** Inspection of the downloaded LNPDB found **one** such source —
> PMID 38424061, a DNA-barcoded in-vivo mouse biodistribution screen: 63 ionizable-lipid
> compositions, 62 with paired **heart vs. liver/lung/spleen/kidney** uptake. This is enough for a
> *single-study exploratory* selectivity analysis, but **not** a generalizable or human- or
> cell-type-resolved cardiac result. Details in `reports/technical/phase1_eda_summary.md`.

Our broader Phase-0 survey still holds for the *cell-type-resolved* case:

- **No open dataset** measures LNP uptake/delivery in **cardiomyocytes** (cell-resolved) against
  non-cardiac controls at formulation resolution. The closest barcoded-screen method (nanoPRISM,
  L12) used **cancer cell lines**, not cardiomyocytes; PMID 38424061 is **organ-level**, not
  cell-type-level.
- Cardiac LNP delivery exists only as **individual wet-lab studies** (e.g. L11, PNAS 2025),
  which are not machine-learnable formulation datasets and are dominated by ApoE-driven
  hepatic tropism confounders.
- The large open LNP datasets (LNP Atlas, LNPDB, AGILE) are **cargo/organ/cell-line
  heterogeneous** and **not cardiac**; most delivery labels are liver or generic cell lines.

**Conclusion:** a cardiac-selectivity *model* trained on open data would require fabricating or
proxying cardiac labels — which is prohibited. So the proposed gap is, today, a **hypothesis**,
not a solvable modelling problem.

## The gap we *can* defensibly close
Three genuine, unresolved problems that the literature itself flags:

1. **Generalisation across studies/databases is unmeasured end-to-end.** L09/L10 assert that
   LNP ML models fail across studies and that manufacturing variables are missing confounders,
   but no work harmonises Atlas + LNPDB + AGILE and reports leave-one-study-out / cross-database
   performance with confidence intervals. We can.
2. **Trustworthiness is under-served.** Existing models rarely say "I don't know." A calibrated
   uncertainty + applicability-domain gate is a concrete, testable contribution.
3. **The cardiac question is asked dishonestly or not at all.** We contribute a transparent,
   reproducible **cardiac-evidence audit** + a **pre-registered wet-lab validation protocol** to
   generate the missing paired data — turning an overclaim into a rigorous open problem statement.

## Revised, defensible research question
> *How well do ML models of LNP physicochemical and delivery performance generalise across
> independent studies and databases, how reliably can they flag their own out-of-domain
> predictions, and what specific experimental data would be required before any cardiac-selective
> prioritisation claim could be made?*

This is honest, novel enough, fully supported by open data, and sets up the cardiac track as
clearly-labelled future work.
