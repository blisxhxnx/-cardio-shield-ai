# DATA SOURCES — CARDIO-SHIELD AI

Date: 2026-12-10 · All entries VERIFIED-TO-EXIST by web search; **none downloaded yet**.
Checksums, retrieval dates, and exact row/column counts are populated in Phase 1 on download.

## Primary (core training corpus)

### LNP Atlas
- Concept DOI: `10.5281/zenodo.17243732` (versioned record also seen as `...733`).
- Paper: *A Comprehensive Dataset of Lipid Nanoparticle Compositions and Properties for Nucleic
  Acid Delivery*, Scientific Data (2025), `10.1038/s41597-025-06456-w`.
- Interactive site: `https://lnp-atlas.kisti.re.kr/`.
- ~1,092 formulations from 63 papers (2005–2025). Licence: **CC BY 4.0** (attribution required).

### LNPDB (external-validation partner)
- Paper: *Lipid Nanoparticle Database towards structure-function modeling and data-driven design*,
  Nature Communications (2026), `10.1038/s41467-026-68818-1`.
- Web tool: `https://lnpdb.molcube.com` · Code: `https://github.com/evancollins1/LNPDB`.
- ~19,528 LNPs; 12,845 unique ionizable lipids; 42 publications. Provides CHARMM force-field files.
- Licence: confirm on download (expected CC BY 4.0).

### AGILE (independent external set)
- Zenodo: `10.5281/zenodo.21422889` (CC BY 4.0) · Code: `https://github.com/bowang-lab/AGILE`.
- Paper: Nature Communications (2024), PMC11282250.
- 1,200 ionizable lipids (SMILES) with HeLa + RAW264.7 transfection; 60k virtual pretrain library.

## Secondary / methodological
- Study-grouped validation supplement, Zenodo `10.5281/zenodo.23381926`.

## Cardiac delivery data
- **None found.** No open dataset measures LNP uptake in cardiomyocytes vs non-cardiac controls.
  nanoPRISM (bioRxiv `10.1101/2021.04.05.438521`) is a barcoded pooled screen on **cancer** lines
  only — a *method template* for a future cardiac screen, not usable cardiac data.

## Retrieval protocol (Phase 1)
1. Download from the official URLs above into `data/raw/<dataset>/` (immutable).
2. Generate SHA-256 checksums → `data/manifests/<dataset>.sha256`.
3. Record retrieval date + file list + version in `data/manifests/<dataset>.json`.
4. Never overwrite raw; all transforms write to `data/interim` / `data/processed`.
5. If a download fails, record the failure — do **not** substitute synthetic data.
