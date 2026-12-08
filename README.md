# Beyond the footprint: the urban consumption gap and the limits of hotspot strategies in city climate governance

Reproducibility package for the article (manuscript CLRC-D-26-00768, revision 2).

## What changed in revision 2

Revision 2 responds to Reviewer 3. It adds analyses and corrects labels. It changes no central result of revision 1.

- **Hotspot set.** The hotspot set is the priority set of the project's Scenario 2, chosen by policy focus. It holds 45% of the baseline. It is not the nine largest categories, which hold 53%. `hotspot_definitions.csv` repeats the hotspot scenario for the nine, twelve, twenty and thirty largest categories. Fig. 2 now marks both shares.
- **Reduction accounting.** `reduction_accounting.json` states the total cut from the 2022 baseline, the part delivered by the reference trend and the share of the levers within the city's portfolio against both reference points. `shapley_sensitivity.csv` recomputes the Shapley decomposition when one parameter changes.
- **Supply-side cut.** The model now accepts category-specific supply-side cuts. `differentiated_technology.csv` tests lower cuts for food and flights. `worked_examples.csv` traces seven categories.
- **Baseline uncertainty.** `baseline_uncertainty.json` and `sobol_with_baseline.csv` vary the level and composition of the 2022 baseline. The main global sensitivity analysis still holds the baseline fixed, so its results are unchanged.
- **One-at-a-time tests.** Three new rows: food and flights at a 50% supply-side cut, and the baseline level at ±10%.
- **Checks.** `check_run.py` adds checks for every new value reported in the revised manuscript.

## Quick start

```bash
python -m pip install -r requirements.txt
./run_all.sh          # macOS, Linux or Git Bash
run_all.bat           # Windows Command Prompt or Anaconda Prompt
```

The run script runs four steps:

```bash
python scripts/revision_model.py data results        # model, factorial design, Shapley, sensitivity, frontier
python scripts/make_figures.py results figures        # Figures 1 to 7 (vector PDF and 600 dpi PNG)
python scripts/make_supplement.py . supplementary     # Supplementary Material A and Table A2
python scripts/check_run.py .                         # checks the run against the values in the manuscript
```

The last step prints one line per check and ends with "All checks passed". It stops with an error if any value differs from the manuscript.

Python 3.10 or later is required. The figures use the Inter typeface when it is installed and fall back to DejaVu Sans otherwise. Only the font changes; the numbers do not.

## Repository structure

```
Beyond_the_Footprint/
├── README.md
├── CITATION.cff
├── requirements.txt
├── run_all.sh                  reproduces revision 2 end to end (macOS, Linux)
├── run_all.bat                 the same for Windows
├── .gitignore
│
├── source/                     original data
│   ├── Scenario_analyzer_Malmo_february_2026_original.xlsx
│   └── Household_consumption_expenditure_ESA2010_current_prices_SEK_million_by_purpose_COICOP_and_year.xlsx
│
├── data/                       cleaned dataset (extracted from source/)
│   ├── baseline_categories.csv                 110 categories, 2022 footprint (Consumption Compass 2.0)
│   ├── scenario_parameters.csv                 reduction potentials and adoption parameters
│   ├── coicop_activity_intensity_crosswalk.csv baseline activity and implied intensity per category
│   ├── sensitivity_results.csv                 one-at-a-time tests of the submitted version
│   └── other CSVs of the submitted version     scenario and category results, summary, validation,
│                                               domain contributions, translation dictionary, notebook outputs
│
├── scripts/
│   ├── revision_model.py       lever-based model and all analyses (revisions 1 and 2)
│   ├── make_figures.py         Figures 1 to 7 (revision 2)
│   ├── make_supplement.py      Supplementary Material A tables and notes (revision 2)
│   ├── check_run.py            checks a run against the manuscript values (revision 2)
│   ├── extract_clean_dataset_from_workbook.py   workbook to CSV extraction (submitted version)
│   ├── build_activity_intensity_crosswalk.py    COICOP crosswalk (submitted version)
│   └── generate_figures.py                      figures of the submitted version
│
├── results/                    outputs of revision_model.py
├── figures/                    Figures 1 to 7 of the revised manuscript
├── supplementary/              Supplementary Material A (md, docx, pdf) and Table_A2_parameters_and_evidence.xlsx
├── notebooks/
│   └── malmo_consumption_gap_reproducible_model.ipynb   notebook of the submitted version
└── archive/
    ├── v1_figures/             figures of the submitted version
    ├── v1_supplementary/       Tables A1 and A2 of the submitted version
    └── r1_supplementary/       Supplementary Material A of revision 1
```

The revision scripts read only four files in `data/`: `baseline_categories.csv`, `scenario_parameters.csv`, `coicop_activity_intensity_crosswalk.csv` and `sensitivity_results.csv`.

**Analyses**

- Shapley decomposition of the reduction by lever.
- Hotspot ceiling.
- One-at-a-time tests and a joint adverse case.
- Variance-based global sensitivity analysis: twelve parameters, Saltelli design, Jansen estimators, 16,384 base samples.
- Target-consistency frontier and technology thresholds.
- Re-spending and volume tests for rebound.
- A two-group equity test.
- Revision 2: hotspot-set definitions, reduction accounting, Shapley shares under alternative parameters, a differentiated supply-side cut, worked category examples and baseline uncertainty.

## Outputs

| File in `results/` | Used in |
|---|---|
| `named_scenarios.csv`, `named_pathways.csv` | Table 3, Fig. 3 |
| `factorial_32.csv`, `shapley.csv` | Fig. 4, Table A4 |
| `cumulative_coverage.csv`, `hotspot_ceiling.json` | Section 4.1, Fig. 2 |
| `domain_contributions_v2.csv` | Fig. 5 |
| `oat_v2.csv` | Table 4, Table A1 |
| `mc_summary.json`, `sobol.csv`, `mc_samples.csv` (regenerated, not tracked) | Section 4.3, Fig. 6 |
| `frontier.npz`, `technology_thresholds.json` | Fig. 7, Sections 4.3 and 5.1 |
| `equity_two_group.csv` | Sections 4.3 and 5.5 |
| `category_inputs_v2.csv`, `v1_validation.csv` | Supplementary Tables A2 and A4 |
| `reduction_accounting.json`, `shapley_sensitivity.csv` | Sections 4.2 and 5.4, Table A5 |
| `hotspot_definitions.csv` | Section 4.1, Table A6 |
| `worked_examples.csv`, `differentiated_technology.csv` | Sections 3.6 and 4.3, Tables A7 and A8 |
| `baseline_uncertainty.json`, `sobol_with_baseline.csv` | Section 4.3, Table A9 |

## Figures

| Figure | Content |
|---|---|
| Fig. 1 | The urban consumption gap as the residual after feasible action (schematic) |
| Fig. 2 | Twenty largest categories, the priority-set ceiling (45%) and the nine largest (53%) |
| Fig. 3 | Scenario pathways and Malmö's target pathway |
| Fig. 4 | Shapley decomposition by lever, coloured by municipal reach |
| Fig. 5 | Domain contributions to the 2050 reduction |
| Fig. 6 | Global sensitivity analysis: output distributions and Sobol indices |
| Fig. 7 | Target-consistency frontier |

## Data sources

- **Consumption Compass 2.0.** Category-level household footprints for Swedish municipalities. Dawkins et al. (2024), *Sustainable Production and Consumption* 52, 63–79, https://doi.org/10.1016/j.spc.2024.10.013.
- **Scenario Analyzer workbook.** Developed in the RISE and City of Malmö project (August to December 2025). It is documented in Vejbrink et al. (2026), RISE Rapport 2026:42.
- **Statistics Sweden (2022).** Household consumption expenditure (ESA2010) by purpose, COICOP, 1980–2021, table 000000SG.
- **Larsson et al. (2018).** Air travel distance of Swedish residents. *Environmental Impact Assessment Review* 72, 137–144, https://doi.org/10.1016/j.eiar.2018.05.013.

## Citation

Please cite the article and this repository (see `CITATION.cff`).

No licence is attached to this repository. For questions about reuse, please contact the corresponding author.
