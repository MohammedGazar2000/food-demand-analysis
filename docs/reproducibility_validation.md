# Reproducibility Validation

## Execution environment

- Interpreter: `.venv/Scripts/python.exe`, Python 3.15.2.
- Required packages were available: pandas, NumPy, scikit-learn, nbformat, nbconvert, ipykernel, Jupyter, Matplotlib, seaborn, SciPy, statsmodels, and Pillow.
- Notebooks were executed sequentially with the `python3` kernel.
- Package installation and upgrades were not performed.

## Notebook execution

| Notebook | Code cells executed | Errors |
|---|---:|---:|
| `01_data_preparation.ipynb` | 16 | 0 |
| `02_data_analysis.ipynb` | 34 | 0 |
| `03_data_visualization.ipynb` | 23 | 0 |

All 73 code cells completed without notebook error outputs. The visualization notebook regenerated the eight PNG figures.

Warnings observed:

- ZMQ RuntimeWarning for Proactor event loop add-reader support.
- IPKernel TCP transport warning; no plain-text secret or private data was placed in repository outputs.

## Numerical reconciliation

| Check | Expected | Re-executed result | Status |
|---|---:|---:|---|
| Records | 456,548 | 456,548 | PASS |
| Total orders | 119,557,485 | 119,557,485 | PASS |
| Observed weeks | 145 | 145 | PASS |
| Meals | 51 | 51 | PASS |
| Categories | 14 | 14 | PASS |
| Centers | 77 | 77 | PASS |
| Missing values | 0 | 0 | PASS |
| Duplicate records | 0 | 0 | PASS |
| Price anomaly flags | 116,101 | 116,101 | PASS |
| Demand outlier flags | 32,937 | 32,937 | PASS |
| Average weekly demand | 824,534.38 | 824,534.379310 | PASS |
| Revenue proxy | 31,922,771,040.11 | 31,922,771,040.11 | PASS |
| Average discount | 5.7195% | 5.719500% | PASS |
| Peak weekly demand | 1,303,457 | 1,303,457 | PASS |
| Minimum weekly demand | 380,065 | 380,065 | PASS |
| Top five category share | 81.40% | 81.399693% | PASS |
| Top 22 meal share | 81.18% | 81.181790% | PASS |
| Highest-to-lowest center ratio | 10.11 | 10.105713 | PASS |
| Pearson discount-demand correlation | 0.205188 | 0.205187586 | PASS |
| Matched promotion differences | 165.04%, 152.54% | 165.04%, 152.54% | PASS |
| Restricted sensitivity differences | 37.23%, 33.77% | 37.23%, 33.77% | PASS |
| High-demand/high-variability meals | 14; 49.2492% | 14; 49.2492% | PASS |

All six prior analytical questions reconciled in their executed notebook outputs. Methods, formulas, sorting, identifiers, and `RANDOM_STATE = 4217` were not changed.

## Date verification

- Unique observed weeks: 145.
- Coverage: January 1, 2024 through October 11, 2026.
- Start intervals are seven days; interval ends are six days after starts; boundaries are continuous.
- Peak: November 25-December 1, 2024 (week 48).
- Minimum: March 3-9, 2025 (week 62).
- Reader-facing dates were regenerated with the validated dataset mappings while technical week identifiers were preserved.

## Figure validation

All eight PNG files exist and opened as valid PNG images at 300-DPI metadata.

| Figure | Dimensions | Changed from backed-up original |
|---|---|---|
| `01_weekly_demand.png` | 3900 x 2100 | No |
| `02_category_pareto.png` | 3900 x 2100 | No |
| `03_meal_pareto.png` | 5400 x 2400 | No |
| `04_center_performance.png` | 4127 x 2980 | No |
| `05_center_type_comparison.png` | 4611 x 2429 | No |
| `06_promotion_analysis.png` | 4002 x 2429 | No |
| `07_discount_demand.png` | 4349 x 2599 | No |
| `08_inventory_priority.png` | 4991 x 3146 | No |

No report or presentation update is indicated because no figure hash changed.

## Dataset and asset integrity

- `data/processed/food_demand_clean.csv` content is numerically identical to the backed-up CSV: 456,548 rows, with matching columns and values.
- Raw datasets were not written by the notebooks or execution commands.
- `git diff --quiet` for raw data, processed data, reports, and `docs/final_report.md` returned no differences.
- Protected PDF, DOCX, PPTX, and final report assets showed no Git changes.
- Original analytical methodology and repository instructions were not modified.
- `.agents/` and `skills-lock.json` remained outside Git staging.

## Warnings and limitations

- **NOT VERIFIED — raw dataset historical hashes:** the previously created baseline CSV contains only `docs/final_report.md`, `AGENTS.md`, and `skills-lock.json`; it contains no entry for any of the four raw datasets. The post-execution CSV contains current SHA-256 values for all four raw datasets, but no pre-execution hash can be compared honestly. Git diff was not used as historical SHA-256 proof for ignored datasets.
- **PASS — available protected baselines:** normalized-path comparison found matching post-execution hashes for `docs/final_report.md`, `AGENTS.md`, and `skills-lock.json`.
- **NOT VERIFIED — protected reports and presentations:** pre-execution SHA-256 entries are unavailable for the PDF, DOCX, and PPTX files, so byte-for-byte preservation cannot be proven by an existing baseline hash.
- Dataset-provided dates remain calendar labels, not independently authenticated historical dates.
- No complete PDF, DOCX, PPTX, or protected-report content was opened or modified.

## Prompt 55 minimal follow-up

### Supplementary hash status

| Item | Status | Result |
|---|---|---|
| `train.csv` | NOT VERIFIED | Post-execution SHA-256: `4340F583F1EC96D823AB1309066CFD122C631332105532C5C6FA24A899777E3F` |
| `test.csv` | NOT VERIFIED | Post-execution SHA-256: `20FEDDBD9C7821E5388270B600EFC329035F2D63F6C2E03A52330D8D3F17F458` |
| `fulfilment_center_info.csv` | NOT VERIFIED | Post-execution SHA-256: `C874F74FA392B2C4DD24A167F32A5BEE68A444B8BF151ACF295CD5D66AA0517F` |
| `meal_info.csv` | NOT VERIFIED | Post-execution SHA-256: `9D8045AF391C492F531C928D7F3D58581C80D0594776D1F4E53C8B29BBFF8F75` |
| `docs/final_report.md` | PASS | Baseline and post-execution normalized-path hashes match. |
| `AGENTS.md` | PASS | Baseline and post-execution normalized-path hashes match. |
| `skills-lock.json` | PASS | Baseline and post-execution normalized-path hashes match. |

The raw-dataset and report-file SHA-256 strings above must not be interpreted as pre/post comparisons.

### Supplementary Q4 verification

Using actual executed notebook results and the original equal-weight formulas:

- Email promotion: `629.34 - 237.45 = 391.89`, divided by `237.45`, equals **165.0418%**; expected approximately 165.04%. **PASS**.
- Homepage feature: `589.96 - 233.61 = 356.35`, divided by `233.61`, equals **152.5447%**; expected approximately 152.54%. **PASS**.
- Restricted email sensitivity: 1,016 matched strata; **37.2299%**. **PASS**.
- Restricted homepage sensitivity: 2,123 matched strata; **33.7743%**. **PASS**.

No mean of individual percentage differences was substituted for these calculations.

### Supplementary Q6 verification

- First aggregated `num_orders` by `meal_id` and `week`: 7,173 observed meal-week rows.
- Sample CV was calculated as sample weekly standard deviation divided by mean weekly demand.
- Median mean-weekly-demand threshold: 10,273.662069.
- Median valid-CV threshold: 0.459784075.
- High-demand/high-variability meals: **14**.
- Their order total: **58,881,135**.
- Demand share: **49.249225%**, approximately 49.2492%.
- Status: **PASS**.

### Supplementary category and date checks

- Category count using `meal_info["category"].nunique()`: **14**. **PASS**.
- Executed Q1 outputs contain November 25-December 1, 2024, March 3-9, 2025, January 1, 2024, and October 11, 2026. **PASS**.

### Overall follow-up status

**PASS** for reproducible Q4, Q6, category, and reader-facing date checks. **NOT VERIFIED** only for raw-dataset historical hashes and protected report/presentation historical hashes because genuine pre-execution baseline entries are unavailable.
