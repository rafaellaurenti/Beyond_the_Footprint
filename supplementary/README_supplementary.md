# Supplementary material (revision 2)

**Beyond the footprint: the urban consumption gap and the limits of hotspot strategies in city climate governance**

This folder holds the supplementary material of revision 2 of manuscript CLRC-D-26-00768.

## Files

| File | Content |
|---|---|
| `supplementary_R2.md` | Supplementary Material A, written by `scripts/make_supplement.py`. Ten notes (S1 to S10) and Tables A1 to A9. |
| `Supplementary_Material_A_R2.docx` | The same document in Word, as submitted to the journal. |
| `Supplementary_Material_A_R2.pdf` | The same document as PDF, with equations rendered. |
| `Table_A2_parameters_and_evidence.xlsx` | Table A2 in full: category-level parameters, evidence codes, baseline rank and membership of the priority hotspot set and the nine largest categories. |
| `table_a1_sensitivity_results.csv`, `table_a2_scenario4_parameters.csv` | Tables of the submitted version, written here by `scripts/extract_clean_dataset_from_workbook.py`. Copies are kept in `archive/v1_supplementary/`. |

## Contents of Supplementary Material A

- Note S1. Baseline, activity data and crosswalk (revised: consumption abroad)
- Note S2. Evidence status of parameters and corrections
- Note S3. Combination of behavioural and technological reductions
- Note S4. Revised model specification (revised: link to Eq. (5), ranges and distributions)
- Note S5. Worked example: meat in the coordinated scenario
- Note S6. Hotspot ceiling and the definition of the hotspot set (revised)
- Note S7. Scope of the generic supply-side cut and worked examples (new)
- Note S8. Baseline uncertainty (new)
- Note S9. Shapley shares and municipal reach (new)
- Note S10. Prices and external shocks (new)
- Tables A1 to A4 (A1 has new rows), Tables A5 to A9 (new)

## Regenerating

`run_all.sh` (or `run_all.bat`) rewrites `supplementary_R2.md` and the Excel table. The Word and PDF versions were converted from the markdown file with pandoc:

```bash
pandoc supplementary/supplementary_R2.md -o supplementary/Supplementary_Material_A_R2.docx
pandoc supplementary/supplementary_R2.md -s --mathml -o supplementary_R2.html   # then print to PDF in a browser
```

The supplementary material of revision 1 is in `archive/r1_supplementary/`.
