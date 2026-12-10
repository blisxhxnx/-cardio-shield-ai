# DATA DICTIONARY — CARDIO-SHIELD AI

Date: 2026-12-10 · **STUB.** Exact columns/units are filled in Phase 1 after the datasets are
downloaded and inspected (the schema below is the *expected* harmonised target, not yet confirmed).

## Expected harmonised schema (target)

| Field | Type | Unit | Notes |
|---|---|---|---|
| record_id | str | — | Unique per row |
| source_dataset | enum | — | atlas / lnpdb / agile |
| source_publication | str | — | DOI or citation key (grouping key for validation) |
| ionizable_lipid_smiles | str | — | Canonicalised + validity-checked (RDKit) |
| helper_lipid | str | — | Standardised name |
| cholesterol_mol_pct | float | mol % | — |
| peg_lipid | str | — | Standardised name |
| ionizable_mol_pct / helper_mol_pct / peg_mol_pct | float | mol % | Must sum within tolerance |
| n_p_ratio | float | — | Nitrogen:phosphate |
| particle_size | float | nm | Z-average where available |
| pdi | float | — | 0–1 |
| zeta_potential | float | mV | — |
| encapsulation_efficiency | float | % | — |
| loading_capacity | float | — | Where reported |
| rna_cargo | enum | — | mRNA / siRNA / saRNA / other |
| cell_model | str | — | **Inspect for any cardiac entries** |
| delivery_endpoint | float | assay-specific | NOT comparable across assays without care |
| manufacturing_method | str | — | e.g. microfluidic; often missing (known confounder) |

## Derived chemical descriptors (RDKit, Phase 1)
MolWt, LogP, TPSA, HBD, HBA, rotatable bonds, ring count, Morgan fingerprints.
Each descriptor's biological relevance must be validated, not assumed.

## Units / naming standardisation rules
- All molar ratios → mol %; verify sums.
- Lipid names → controlled vocabulary mapping table (`data/manifests/lipid_name_map.csv`, TBD).
- Flag and log every unit conversion and every imputed/missing value.
