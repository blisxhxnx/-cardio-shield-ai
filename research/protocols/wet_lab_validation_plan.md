# Wet-Lab Validation Plan (PROPOSED — for a future collaborating laboratory)

Date: 2026-12-10 · Status: **PROPOSAL. No experiments have been performed.**
This plan must be reviewed and approved by qualified biomedical researchers and the relevant
institutional biosafety/animal-ethics committees before any execution. It is **not** a clinical
protocol and implies no human use.

## Purpose
Generate the **missing paired, cell-type-resolved cardiac-vs-non-cardiac delivery data** that the
open datasets do not contain, to test whether the computational heart-selectivity hypothesis
(from PMID 38424061, single-study, organ-level, mouse) holds under controlled, cell-resolved,
functional conditions.

## Candidates to test
The top-ranked heart-selective compositions from `experiments/results/cardiac_selectivity_exploratory.csv`
(a shared DOPE / Cholesterol / DMPE-PEG2000 / 35 mol% IL backbone with varying ionizable-lipid
tails), plus formulations spanning the predicted selectivity range (positive, neutral, negative)
so the assay can detect a true gradient rather than confirm a single pick.

## Stage 1 — Formulate & characterise (physicochemical)
1. Prepare LNPs by microfluidic mixing (established protocol; record all manufacturing parameters —
   flow rate ratio, total flow rate, chip, buffer, N/P — as these are known confounders).
2. Measure particle size + PDI (DLS).
3. Measure zeta potential.
4. Measure RNA encapsulation efficiency (RiboGreen).
5. Assess RNA integrity (gel / TapeStation / Bioanalyzer).
Pass criteria (typical, lab to confirm): size 60–120 nm, PDI < 0.2, EE > 80%.

## Stage 2 — Delivery in cell models (the cardiac selectivity test)
Cargo: a reporter mRNA (e.g. FLuc or eGFP) for functional expression (NOT just uptake).
Cell models (cell-type resolved — the gap the open data cannot fill):
- Human iPSC-derived cardiomyocytes (hiPSC-CMs).
- Human cardiac fibroblasts.
- Human cardiac microvascular endothelial cells.
- Non-cardiac controls: primary/HepG2 hepatocytes (liver is the default LNP sink) and HeLa.
Readouts: reporter expression (luminescence/flow), cellular uptake (labelled lipid/RNA), and
cell viability — all at matched dose and time points.

## Stage 3 — Define selectivity rigorously
Selectivity = cardiomyocyte functional delivery relative to non-cardiac controls, **viability-gated**
and dose/time-matched. Prefer a normalized difference or a mixed-model contrast over a raw ratio
(avoids divide-by-near-zero). Report per-cell-type, not a single index.

## Controls (mandatory)
Untreated cells; free RNA; empty LNP; an established reference LNP (e.g. a benchmark ionizable
lipid formulation); non-targeting RNA; positive/negative assay controls.

## Replicates & power
≥3 independent biological replicates × ≥3 technical replicates per condition. Provide a formal
power calculation once effect-size and variance estimates from a pilot are available
(placeholder — to be computed with the lab's historical assay variance). Pre-register the
analysis plan.

## Biosafety / ethics
BSL and institutional approvals as required for the cell lines, any viral reprogramming reagents,
and (if an in-vivo arm is added later) IACUC/animal-ethics approval. hiPSC use per institutional
stem-cell oversight.

## What a successful result would (and would not) show
Would support: a cell-type-resolved, functional cardiac-vs-control delivery difference for specific
compositions. Would NOT show: human efficacy, safety, or clinical suitability — those require
separate, later, regulated studies.
