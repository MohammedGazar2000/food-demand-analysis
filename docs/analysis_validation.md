# Task 3: Data Analysis - Final Validation

## Scope and overall result

**Overall audit: PASS, with documented methodological and runtime warnings.**

Audited notebook: [notebooks/02_data_analysis.ipynb](../notebooks/02_data_analysis.ipynb).
The notebook was fully re-executed with the project `.venv`; `nbformat.validate`
passed and all 34 code cells completed with zero error outputs. No charts were
created, Task 4 was not started, and no commit or push was made.

## Requirements checklist

| Requirement | Status | Verified evidence |
|---|---|---|
| Required overall KPIs | PASS | 456,548 records; 119,557,485 orders; 145 weeks; average weekly demand 824,534.38; revenue 31,922,771,040.11 dataset price units; mean row-level discount 5.7195%; email rate 8.1152%; homepage rate 10.9200%; either-promotion rate 14.8230%. |
| Q1 - weekly demand | PASS | Aggregated and reconciled all 145 consecutive weeks; reported distribution, extremes, WoW changes, rolling average, and first/last 10-week comparison. |
| Q2 - category/meal concentration | PASS | Category and meal totals/shares reconcile; smallest sets reaching at least 80% and crossing entities are reported. |
| Q3 - fulfillment centers | PASS | All 77 centers represented; center/type totals reconcile; center-attribute and observed-week checks included; operational-area correlations reported. |
| Q4 - promotion comparisons and tests | PASS | Separate email/homepage comparisons use eligible meal-center groups, explicit denominators, test/effect/interval outputs, overlap and discount sensitivity, and limitations. |
| Q5 - discount/demand relationship | PASS | Discount groups, overall and promotion-stratified correlations, within-meal-center analysis, and sparse fixed-effects regression are executed and reconciled. |
| Q6 - meal variability/inventory planning | PASS | Weekly meal totals were aggregated before calculating per-meal sample SD, CV, rankings, relative classifications, and coverage sensitivity. |
| Record, order, week, meal, and center totals | PASS | 456,548 records; 119,557,485 orders; 145 weeks; 51 meals; 77 centers. Q6 has 7,173 observed meal-week rows and inserts no absent combinations. |
| Demand-share and aggregation reconciliation | PASS | Weekly, category, meal, center, discount segment, and Q6 inventory-class totals reconcile; reported shares sum to 100% within the notebook's numerical tolerance. |
| Discount sign-group and revenue audit | PASS | Fresh results match executed KPI/Q5 outputs; weighted mean and seven segment revenues reconcile to direct revenue. Details are below. |
| Promotion statistical assumptions | WARNING | Exact sign tests are implemented on meal-center condition means, not randomly paired weeks. Groups share meals and centers, so independence is not established; the notebook labels ordinary paired-test inference exploratory. |
| Discount correlations and regression inference | WARNING | Ordinary row-level correlation p-values do not account for repeated observations. The regression uses two-way clustering, but its small-sample correction does not fully account for absorbed fixed-effect degrees of freedom. |
| Missing meal-week handling | PASS | No absent meal-week combinations are filled with zero. Six meals have incomplete week coverage and are identified in the coverage sensitivity analysis. |
| Association versus causation | PASS | Promotional and discount results are described as observational associations; the notebook does not claim causal effects. Revenue is not presented as profit. |
| Relative inventory classifications | PASS | Median thresholds and `>=` equality rules are documented; the report says they are dataset-relative, not universal stock standards. |
| Reproducibility constant and comment | PASS | `RANDOM_STATE = 4217` and the `# fda-2026` comment are present in the setup cell. |
| Portable data paths | PASS | Notebook locates the processed data using `Path.cwd()` and a parent-directory fallback; no personal absolute path is embedded. |
| Full `.venv` execution and notebook format | PASS | Python 3.15.2; 34/34 code cells executed; zero error outputs; `nbformat.validate` passed before and after execution. |
| Credentials, personal paths, and raw row previews | PASS | Notebook source/output scan found no credential-like literals, user-home absolute paths, or raw-data preview calls. Displayed tables are validation aggregates or grouped summaries. |
| Git ignore rules | PASS | `.gitignore` ignores `.venv/` and `/data/`; `git check-ignore -v` confirmed the environment, raw files, and processed file. |
| Source data fingerprints | PASS | SHA-256 snapshots for all four raw datasets and the processed dataset matched before and after full notebook execution. |
| Temporary builders | PASS | No `.q*_update.py`, `.q*_build.py`, or `*_update.py` temporary notebook builder remained after the run. |
| Charts / Task 4 / commit / push | PASS | No chart outputs were added; Task 4 was not started; no commit or push was made. |

## Verified KPI results

| Metric | Executed result |
|---|---:|
| Records | 456,548 |
| Total orders | 119,557,485 |
| Observed weeks | 145 |
| Average weekly demand | 824,534.38 orders |
| Revenue | 31,922,771,040.11 dataset price units (currency unspecified) |
| Mean row-level discount | 5.71950027% |
| Email promotion rate | 8.1152% |
| Homepage feature rate | 10.9200% |
| Either-promotion rate | 14.8230% |

### Independent discount and revenue audit

The audit recalculated from `df`, compared with the executed KPI/Q5 Python
variables, and found no numerical discrepancy requiring correction.

| Discount sign | Records | Mean discount |
|---|---:|---:|
| Positive | 229,687 | 11.718625% |
| Zero | 110,760 | 0.000000% |
| Negative | 116,101 | -0.692409% |

The count-weighted sign-group mean is 5.71950027%, equal to the overall
row-level mean. All seven independent discount-segment revenues matched their
previous executed values:

| Discount segment | Recalculated revenue (dataset price units) |
|---|---:|
| Negative (<0%) | 7,149,041,991.54 |
| No discount (=0%) | 6,544,793,235.23 |
| Low (>0% to 5%) | 7,010,487,948.25 |
| Moderate (>5% to 10%) | 471,209,185.80 |
| Medium-high (>10% to 20%) | 4,111,640,984.38 |
| High (>20% to 30%) | 3,071,852,083.84 |
| Very high (>30%) | 3,563,745,611.07 |

Direct revenue and the sum of segment revenue both execute as
31,922,771,040.11000061 in floating-point representation; their calculated
difference is 0.00000000 dataset price units (and both display as 31,922,771,040.11
to cents).

## Key executed findings by question

### Q1 - Weekly demand

- Mean 824,534.38; median 809,625; sample SD 125,670.29 orders per week.
- Minimum: 380,065 orders during March 3-9, 2025 (week 62). Maximum:
  1,303,457 during November 25-December 1, 2024 (week 48).
- Five highest-demand weeks: 48, 5, 60, 53, and 100. Five lowest: 62, 97, 16,
  29, and 35.
- Largest WoW increase: 113.6674% from March 3-9, 2025 (week 62) to
  March 10-16, 2025 (week 63) (+432,010 orders).
- Largest WoW decrease: -55.8118% from February 24-March 2, 2025 (week 61)
  to March 3-9, 2025 (week 62) (-480,040 orders).
- Weeks 1-10, January 1-March 10, 2024, averaged 830,448.80 orders;
  weeks 136-145, August 3-October 11, 2026, averaged 746,028.00,
  10.1657% lower relative to the first-period mean.
- All 145 weekly totals sum to 119,557,485. The notebook describes fluctuation
  and endpoint change without attributing them to promotions or seasonality.

### Q2 - Category and meal demand concentration

- The leading category is Beverages: 40,480,525 orders (33.86%).
- Five of 14 categories reach 80%; Pizza crosses the threshold, from 75.22% to
  81.40%.
- The leading meal is 2290 (Rice Bowl, Indian): 9,770,303 orders (8.17%).
- Twenty-two of 51 meals reach 80%; meal 1558 (Pizza, Continental) crosses it,
  from 79.72% to 81.18%.
- The measured top-three-category share is 66.07%; the top 11 meal share is
  56.93%, so a strict 80/20 pattern is not observed.

### Q3 - Fulfillment-center performance

- All 77 centers and 11,140 observed center-week groups were represented;
  center and center-type order totals reconcile.
- Center 13 is highest by total orders (4,296,545) and average weekly orders
  (29,631.34). Center 91 is lowest by both (425,160 total; 2,932.14 per
  observed week).
- TYPE_A has the greatest aggregate demand: 68,978,517 orders (57.69%) across
  43 centers. TYPE_B has the highest average total orders per center
  (1,999,738.20) and mean weekly demand per center (13,982.63).
- At center level, op_area correlations with average weekly demand are Pearson
  0.7211 and Spearman 0.6837 (n=77). The op_area unit is undocumented; these
  associations are not causal or efficiency measures.

### Q4 - Promotions and statistical testing

- Unadjusted records and mean orders: email 419,498 unpromoted
  (mean 229.26) vs 37,050 promoted (631.10); homepage 406,693 unpromoted
  (221.05) vs 49,855 promoted (594.88). These are descriptive row-level
  comparisons.
- Comparable meal-center groups: email 2,830 eligible / 767 excluded; homepage
  2,928 eligible / 669 excluded. Equal-weight differences are +391.89 orders
  (+165.04%) for email and +356.35 (+152.54%) for homepage.
- Exact two-sided paired sign tests: email 2,795 positive of 2,830
  (98.76%; net sign effect 0.9753); homepage 2,821 positive of 2,928
  (96.35%; net sign effect 0.9269). Both two-sided p-values and Holm-adjusted
  p-values are <1e-300. Median-difference 95% intervals are 178.77-202.33
  orders (email) and 164.07-182.05 (homepage).
- Both promotions occur in 19,231 records (4.21%). Discount/caliper sensitivity
  retains 1,016/5,033 email strata (20.19%) and 2,123/5,131 homepage strata
  (41.38%); corresponding equal-stratum differences are 37.23% and 33.77%.
- Shared meals/centers undermine group independence; the notebook explicitly
  treats the ordinary sign-test inference as exploratory, not causal.

### Q5 - Discount and demand

- Row-level Pearson correlation is 0.205188 and Spearman is 0.121813
  (n=456,548; conventional p-values <1e-300). The notebook notes dependence
  among repeated meal-center-week observations.
- Pearson correlations are positive within each promotion margin: email off/on
  0.067018/0.172649 (n=419,498/37,050); homepage off/on
  0.095100/0.175108 (n=406,693/49,855). These strata are descriptive and the
  promotion flags overlap.
- The >30% discount group has the highest mean orders per record (520.62).
  There are 3,594 eligible meal-center within-group correlations (3 excluded
  for fewer than three records); median 0.454896, mean 0.426330,
  interquartile range 0.213295-0.658321.
- Regression specification: `log1p(num_orders)` on discount percentage, email
  flag, homepage flag, meal-center fixed effects, and week fixed effects.
  Sparse fixed-effect absorption avoids a dense dummy matrix. n=456,548;
  two-way clustered by 3,597 meal-center groups and 145 weeks.
- Discount coefficient per percentage point: 0.015227 (clustered SE 0.000564;
  95% CI 0.014112-0.016342; p=3.317e-58). Promotion coefficients are 0.542678
  for email (SE 0.024642; 95% CI 0.493971-0.591384; p=5.987e-48) and 0.415814
  for homepage (SE 0.011242; 95% CI 0.393593-0.438035; p=2.070e-75). The
  coefficient is an adjusted association on the log1p scale, not a causal
  effect.

### Q6 - Meal variability and inventory planning

- Raw records and orders reconcile; 7,173 observed meal-week aggregates,
  51 meals, and 145 weeks. No absent meal-week combinations were added.
- Sample SD (`ddof=1`) is calculated across each meal's observed weekly
  aggregates. All 51 CVs are defined and nonnegative; meal totals reconcile to
  119,557,485 orders and shares to 100%.
- Highest volume: meal 2290, 9,770,303 orders. Highest CV: meal 2444,
  CV 1.205010 (120.5010%). The complete top/bottom CV and top-volume tables,
  including all per-meal metrics, are in the notebook.
- Relative thresholds: median mean-weekly demand 10,273.662069 orders; median
  CV 0.459784. High/high classification: 14 meals, 58,881,135 orders (49.2492%);
  high/low: 12, 44,539,754 (37.2538%); low/high: 12, 8,644,891 (7.2307%);
  low/low: 13, 7,491,705 (6.2662%). Equality is assigned to the high group.
- Classification meal IDs: high/high 1109, 1207, 1230, 1558, 1727, 1754, 1962,
  1971, 2290, 2322, 2490, 2569, 2581, 2826; high/low 1062, 1311, 1525, 1778,
  1878, 1885, 1993, 2539, 2640, 2664, 2704, 2707; low/high 1248, 1445, 1571,
  2104, 2304, 2306, 2444, 2492, 2631, 2760, 2867, 2956; low/low 1198, 1216,
  1247, 1438, 1543, 1770, 1803, 1847, 1902, 2126, 2139, 2494, 2577.
- Forty-five meals cover all 145 weeks; six are incomplete: meals 1571, 2104,
  and 2956 have 87 observed weeks; 2490 has 125; 2569 has 129; 2664 has 133.
  Two incomplete meals occur in the full-data top-ten CV ranking; the full and
  complete-only top-ten lists share eight meals.
- These dataset-relative groups can guide monitoring, but no exact safety
  stock is prescribed without lead-time, service-level, and availability data.

## Statistical methods, limitations, and warnings

- Q1 uses chronologically sorted week numbers, `pct_change()`, and a trailing
  four-week average. No calendar dates or unsupported causal explanations are
  introduced.
- Q2 cumulative demand shares are computed after sorting; the smallest
  category/meal prefix includes the item that crosses 80%.
- Q3 average weekly demand uses observed weeks; absent center-week records are
  not treated as zero.
- Q4 compares the two promotion flags separately within meal-center groups.
  The exact sign test addresses skew without random weekly pairing; Holm
  adjustment covers the two primary tests. Dependence across groups means
  inferential results remain exploratory.
- Q5 provides Pearson and Spearman correlation with conventional row-level
  p-values, and a descriptive fixed-effects regression with two-way clustered
  standard errors. Correlation p-values do not model repeated-measure
  dependence; clustered regression uncertainty is approximate and does not
  remove unmeasured confounding.
- Q6 CV is based on observed weekly totals and sample SD. Missing meal-week
  records are unknown, not zero; incomplete coverage can affect CV rankings.
- All promotional and discount findings are observational associations.
  Dataset price-unit revenue is not accounting revenue or profit.

## Reproducibility, publication safety, and skills

- The full notebook was run from the repository root using `.venv` and its
  declared `.venv (Python)` kernel. Runtime versions: Python 3.15.2,
  pandas 3.1.2, NumPy 2.5.5, SciPy 1.18.1, Statsmodels 0.15.0, nbformat 5.11.1.
- Notebook code uses relative project discovery, includes
  `RANDOM_STATE = 4217` and `# fda-2026`, and contains no embedded user-home
  absolute paths.
- A scan of notebook code and saved outputs found no credential-like literals
  or raw-data row previews. Displayed data are aggregate summaries, rankings,
  missingness/dtype counts, or validation tables.
- `.gitignore` ignores `.venv/` and `/data/`; `git check-ignore -v` confirmed
  `.venv`, all raw dataset paths, and the processed dataset.
- SHA-256 fingerprints of `train.csv`, `test.csv`, `meal_info.csv`,
  `fulfilment_center_info.csv`, and `food_demand_clean.csv` matched before and
  after full execution.
- Session skill activation records document use of
  `demand-kpi-analysis`, `exploratory-data-analysis`,
  `promotion-effect-analysis`, and `statistical-analysis`. These names describe
  procedural guidance used during the Task 3 analyses; they are not notebook
  runtime dependencies.

## Unresolved issues

**WARNING:** No blocking calculation or execution failures remain. Statistical
dependence, observational confounding, undocumented currency/op_area units, and
incomplete meal-week coverage remain limitations of the supplied dataset.

**WARNING:** Notebook execution emitted non-fatal Windows Jupyter Proactor and
unencrypted TCP-kernel transport warnings. They did not cause cell errors; all
34 code cells completed and the notebook validated.
