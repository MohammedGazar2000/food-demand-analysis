# Sufra Express — Food Demand Analysis

### Demand Trends, Promotion Performance, Inventory Priorities & Machine Learning Forecasting

[![Python](https://img.shields.io/badge/Python-Data%20Analysis-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Analysis-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Analysis-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C)](https://matplotlib.org/)
[![SciPy](https://img.shields.io/badge/SciPy-Statistics-8CAAE6)](https://scipy.org/)
[![Statsmodels](https://img.shields.io/badge/Statsmodels-Statistical%20Models-4051B5)](https://www.statsmodels.org/)

An evidence-led analysis of recorded meal demand, promotions, prices, fulfillment-center demand, and relative inventory priorities. The project uses Python notebooks and validated descriptive and statistical analyses to support business review; it also includes an evaluated optional demand-forecasting experiment, without claiming causal effects or an operational inventory system.

<div dir="rtl" lang="ar" align="right">
  <h2>ملخص المشروع بالعربية</h2>
  <p><strong>فكرة المشروع:</strong> تحليل بيانات الطلب الأسبوعي على الوجبات لدعم فهم اتجاهات الطلب، وتركيزه، والارتباطات المرصودة بالعروض والخصومات، واختلاف الأحجام بين مراكز التجهيز.</p>
  <p><strong>أهداف التحليل:</strong> إعداد البيانات والتحقق منها، وقياس مؤشرات الأداء، والإجابة عن ستة أسئلة تحليلية، وربط النتائج بفرص تخطيط الطلب والتسويق والمراكز ومتابعة المخزون.</p>
  <p><strong>أهم النتائج:</strong> حققت 5 فئات 81.40% من الطلب، وحققت 22 وجبة 81.18%. وظهر ارتباط ترويجي موجب في المقارنات المطابقة، لكنه تقلص في تحليل الحساسية ولا يثبت السببية. كما صُنفت 14 وجبة ضمن الطلب والتذبذب المرتفعين، دون أن يعني ذلك تحديد كمية مخزون جاهزة.</p>
  <p><strong>القيمة الإدارية:</strong> توفر النتائج أساسًا لترتيب المراجعة وجمع البيانات وتصميم تجارب وتقييمات لاحقة؛ ولا تثبت تحسنًا تشغيليًا أو ربحية.</p>
  <p><strong>التعلم الآلي:</strong> حققت الغابة العشوائية المحسنة MAE قدره 70.37، بانخفاض 36.21% عن المرجع. بلغ الطلب المتوقع 8,515,855 طلباً خلال عشر فترات؛ لا توجد قيم فعلية مستقبلية لقياس الدقة.</p>
  <p><a href="docs/final_report.md"><strong>التقرير التجاري العربي الكامل</strong></a></p>
  <p><a href="reports/Sufra_Express_Final_Report_AR.pdf"><strong>نسخة التقرير بصيغة PDF</strong></a> | <a href="reports/Sufra_Express_Final_Report_AR.docx"><strong>نسخة التقرير بصيغة Word</strong></a></p>
  <p><a href="reports/Sufra_Express_Analysis_Expanded_AR.pdf"><strong>العرض التقديمي بصيغة PDF</strong></a> | <a href="reports/Sufra_Express_Analysis_Expanded_AR.pptx"><strong>العرض التقديمي بصيغة PowerPoint</strong></a></p>
</div>

> **Dataset date note:** The supplied date labels span January 1, 2024 – October 11, 2026. They were checked for internal consistency but have not been independently verified as historical dates.

## Project Overview

Food demand varies across meals, categories, weeks, and fulfillment centers. This project examines the available training records and reference tables to describe those patterns and identify questions that could inform demand planning, marketing evaluation, fulfillment-center planning, and inventory prioritization. The findings are observational; they do not establish why demand changed or whether an operational action would be profitable.

### Analytical Questions

1. **Weekly demand:** How did total demand vary over the observed period, and how did the first and last ten-week averages compare?
2. **Demand concentration:** How much demand is concentrated among food categories and meals?
3. **Fulfillment centers:** How do total and average demand differ across centers and center types?
4. **Promotions:** How is demand associated with email promotions and homepage featuring for comparable meal-center groups?
5. **Discounts:** How does recorded demand vary with discount levels and what associations remain in stratified and fixed-effects analyses?
6. **Variability and inventory priorities:** Which meals combine relatively high average demand and high observed demand variability?

### Workflow

1. Inspect and integrate the training data with meal and fulfillment-center lookup tables.
2. Validate merge keys, row counts, order totals, missingness, duplicate records, prices, demand outliers, and observation gaps.
3. Prepare a local analysis dataset while preserving the original values and flagging review candidates.
4. Calculate KPIs and answer Q1–Q6 using descriptive and statistical methods.
5. Create and validate eight descriptive PNG figures and reconcile reported values against saved notebook outputs.
6. Run temporal forecasting experiments, refit the selected model, and generate eight additional figures plus an executed verification notebook.

## Dataset Overview

| File | Contents and use |
|---|---|
| `train.csv` | 456,548 weekly meal-center records, including order counts, prices, promotion flags, and time identifiers. Used for the descriptive analysis. |
| `test.csv` | 32,573 future input records; used only for forecasting, not descriptive Q1–Q6 analysis. |
| `fulfilment_center_info.csv` | Reference attributes for 77 fulfillment centers. |
| `meal_info.csv` | Reference category and cuisine attributes for 51 meals. |
| `data/processed/food_demand_clean.csv` | Prepared local dataset generated by the data-preparation notebook. It preserves all 456,548 records and adds review flags. |

The analyzed training records contain **119,557,485 orders** across **145 observed weeks**, **51 meals**, **14 categories**, and **77 fulfillment centers**. The supplied date range is **January 1, 2024 – October 11, 2026**; the dates are dataset-provided labels and have not been independently confirmed against an external historical calendar.

The original CSVs and prepared dataset are local-only. The repository `.gitignore` excludes the entire `/data/` directory, so raw and processed data are not included in GitHub. Reproduction requires access to the four original files from an authorized source. No dataset download URL is provided here because none is verified in the project artifacts.

## Key Performance Indicators

| KPI | Verified value | Interpretation |
|---|---:|---|
| Total orders | 119,557,485 | Sum of `num_orders` across the analyzed training records. |
| Analyzed records | 456,548 | Record count; not the number of orders. |
| Average weekly demand | 824,534.38 orders | Mean of the 145 observed weekly order totals. |
| Mean orders per record | 261.8728 | Total orders divided by analyzed records. |
| Revenue proxy | 31,922,771,040.11 dataset price units | Sum of `checkout_price × num_orders`; the currency is undocumented. This is not confirmed accounting revenue or profit. |
| Average discount | 5.7195% | Arithmetic mean of eligible record-level discounts; negative discounts were retained. |
| Email promotion rate | 8.1152% | Share of valid observed email flags equal to 1. |
| Homepage feature rate | 10.9200% | Share of valid observed homepage flags equal to 1. |
| Either-promotion rate | 14.8230% | Share of records with at least one of the two flags equal to 1; overlapping flags are counted once. |

The KPI calculations and denominators are documented in the [analysis validation](docs/analysis_validation.md) and [Arabic report](docs/final_report.md). Promotion rates describe frequency, not effectiveness.

## Key Analytical Findings

### Q1 — Weekly Demand

- Weekly demand ranged from **380,065 orders** during **March 3–9, 2025** to **1,303,457 orders** during **November 25–December 1, 2024**.
- The first ten observed weeks, **January 1–March 10, 2024**, averaged **830,448.80** orders per week. The last ten, **August 3–October 11, 2026**, averaged **746,028.00**, approximately **10.17% lower**.
- These are descriptions of the observed series, not evidence of seasonality or a cause for the change.

### Q2 — Category and Meal Concentration

- **Beverages** led categories with **40,480,525 orders (33.86%)**. Five of 14 categories accounted for **81.40%** of demand.
- Meal **2290** led meals with **9,770,303 orders (8.17%)**. Twenty-two of 51 meals accounted for **81.18%**.
- The observed distribution does not follow a strict 80/20 split.

### Q3 — Fulfillment Centers

- The highest-to-lowest center total-demand ratio was approximately **10.11**.
- **TYPE_A** led aggregate demand with **68,978,517 orders (57.69%)** across 43 centers; **TYPE_B** led average total orders per center at **1,999,738.20** across 15 centers.
- Demand volume is not a measure of operational efficiency, productivity, service quality, or profitability.

### Q4 — Promotion Associations

- In matched meal-center comparisons, the equal-weight mean relative differences were **165.04%** for email promotions and **152.54%** for homepage featuring.
- Restricted sensitivity comparisons yielded **37.23%** and **33.77%**, respectively, with different and smaller matched coverage.
- Exact two-sided sign tests with Holm adjustment were statistically significant in the executed analysis. Because the data are observational and meal-center groups are not fully independent, inference is exploratory and does not establish causation.

### Q5 — Discounts and Demand

- Overall record-level Pearson correlation between discount and orders was **0.205188**; among records with neither promotion, it was **0.025801**.
- Mean demand across discount bands was non-monotonic. Correlation and fixed-effects regression results are adjusted or descriptive associations, not causal estimates.
- The revenue proxy uses undocumented dataset price units and does not include verified costs or margins.

### Q6 — Variability and Inventory Priorities

- **14 meals** were classified as high-demand/high-variability using dataset medians; together they represented **58,881,135 orders (49.2492%)**.
- **Six meals** had incomplete observed-week coverage. Absent meal-week records were not treated as zero demand.
- The median-based groups are screening categories, not service-level standards or safety-stock quantities.

See the [full Arabic report](docs/final_report.md) for calculation details, tables, figure interpretations, recommendations, and study limitations.

## Visualization Gallery

Four figures are embedded below as representative views of time trends, demand concentration, promotion comparisons, and inventory prioritization. The figure files are unchanged.

### Weekly Demand

![Weekly orders with a trailing four-week moving average, dataset-provided dates, and overall mean reference.](reports/figures/01_weekly_demand.png)

### Category Demand Concentration

![Ranked category demand and cumulative share, showing the five categories that cross 80 percent.](reports/figures/02_category_pareto.png)

### Promotion Comparison and Sensitivity

![Matched promotion demand differences alongside the restricted sensitivity estimates.](reports/figures/06_promotion_analysis.png)

### Meal Inventory Priorities

![Meal-level mean weekly demand and coefficient of variation, divided by dataset-median thresholds.](reports/figures/08_inventory_priority.png)

### All Figures

| Figure | Description |
|---|---|
| [01 — Weekly demand](reports/figures/01_weekly_demand.png) | Weekly totals, four-week moving average, and observed date labels. |
| [02 — Category Pareto](reports/figures/02_category_pareto.png) | Category order totals and cumulative demand share. |
| [03 — Meal Pareto](reports/figures/03_meal_pareto.png) | Meal order totals and cumulative demand share. |
| [04 — Center performance](reports/figures/04_center_performance.png) | Highest- and lowest-demand centers. |
| [05 — Center-type comparison](reports/figures/05_center_type_comparison.png) | Total demand and average orders per center type. |
| [06 — Promotion analysis](reports/figures/06_promotion_analysis.png) | Matched promotion comparisons and restricted sensitivity results. |
| [07 — Discount and demand](reports/figures/07_discount_demand.png) | Mean record-level orders across discount bands. |
| [08 — Inventory priority](reports/figures/08_inventory_priority.png) | Meal-level average demand, variability, and coverage markers. |

## Technologies and Methods

### Technologies

- **Python, Pandas, and NumPy:** data loading, joins, validation, grouping, and calculations.
- **Jupyter Notebooks:** reproducible project workflow across preparation, analysis, and visualization notebooks.
- **Matplotlib:** the saved figures and chart styling.
- **SciPy:** statistical tests and sparse linear algebra used in the analytical workflow.
- **Statsmodels:** two-way cluster-robust covariance calculations for the fixed-effects analysis.
- **Git and GitHub:** version control and repository hosting.
- **GitHub Copilot Agent:** AI-assisted exploration, documentation, and development, with numerical checks against saved evidence.

Seaborn is listed in `requirements.txt`, but the final visualization notebook uses Matplotlib directly. `scikit-learn` implements the Linear Regression and Random Forest forecasting extension. The notebooks were validated locally with **Python 3.15.2**. Dependencies in `requirements.txt` are not version-pinned, and other Python environments have not been certified by these project artifacts.

### Analytical Methods

- Data integration with validated many-to-one joins; row-count and order-total reconciliation.
- Missingness, duplicate, price, potential-outlier, date-label, and missing-observation audits.
- Descriptive statistics and exploratory data analysis.
- Pareto rankings and cumulative demand shares for categories and meals.
- Separate matched meal-center comparisons for email and homepage promotion status.
- Exact two-sided sign tests on matched meal-center mean differences, with Holm multiple-testing adjustment.
- Restricted promotion sensitivity analysis by other-promotion status and discount caliper.
- Pearson and Spearman correlations, including stratified and within-meal-center summaries.
- Fixed-effects regression with meal-center and week effects and two-way clustered standard errors.
- Meal-level sample coefficient of variation (`ddof=1`) and median-based demand/variability screening groups.

All promotion and discount findings are interpreted as observational associations. Missing observations are kept distinct from zero demand.

## Repository Structure

```text
.
├── .github/
│   ├── instructions/
│   │   ├── python-data-quality.instructions.md
│   │   └── reporting-evidence.instructions.md
│   └── skills/
│       ├── demand-kpi-analysis/SKILL.md
│       └── promotion-effect-analysis/SKILL.md
├── docs/
│   ├── date_reporting_validation.md
│   ├── reproducibility_validation.md
│   ├── final_technical_audit.md
│   ├── ml_validation.md
│   ├── analysis_validation.md
│   ├── cleaning_decisions.md
│   ├── final_report.md       # workspace report deliverable
│   ├── report_plan.md        # workspace planning document
│   ├── skills_discovery.md
│   ├── skills_testing.md
│   └── visualization_validation.md
├── notebooks/
│   ├── 01_data_preparation.ipynb
│   ├── 02_data_analysis.ipynb
│   ├── 03_data_visualization.ipynb
│   └── 04_demand_forecasting.ipynb
├── src/
│   ├── forecast_baseline.py
│   ├── forecast_charts.py
│   ├── forecast_data.py
│   ├── forecast_final_evaluation.py
│   ├── forecast_future.py
│   ├── forecast_linear.py
│   ├── forecast_random_forest.py
│   └── forecast_validation.py
├── reports/
│   ├── Sufra_Express_Final_Report_AR.docx
│   ├── Sufra_Express_Final_Report_AR.pdf
│   ├── Sufra_Express_Analysis_Expanded_AR.pptx
│   ├── Sufra_Express_Analysis_Expanded_AR.pdf
│   └── figures/
│       ├── 01_weekly_demand.png
│       ├── 02_category_pareto.png
│       ├── 03_meal_pareto.png
│       ├── 04_center_performance.png
│       ├── 05_center_type_comparison.png
│       ├── 06_promotion_analysis.png
│       ├── 07_discount_demand.png
│       ├── 08_inventory_priority.png
│       ├── 09_ml_model_mae_comparison.png
│       ├── 10_ml_validation_comparison.png
│       ├── 11_ml_actual_vs_predicted.png
│       ├── 12_ml_weekly_error.png
│       ├── 13_ml_feature_importance.png
│       ├── 14_ml_future_weekly_forecast.png
│       ├── 15_ml_future_category_forecast.png
│       └── 16_ml_future_center_type_forecast.png
├── AGENTS.md
├── README.md
└── requirements.txt
```

`data/raw/` and `data/processed/` are local-only, ignored directories and are intentionally excluded from the tree and GitHub. The report, presentation, and planning document are repository deliverables. Local third-party skill installations are not shown as repository contents.

## Reproducing the Analysis

### Prerequisites

- Git and Python with `venv` and `pip`.
- Access to the four original CSV files from an authorized dataset source.
- The local notebook run was validated with Python 3.15.2. The project does not define a tested support range, and dependencies are not pinned to exact versions.

### Windows PowerShell

From a parent directory where you want the repository:

```powershell
git clone https://github.com/MohammedGazar2000/food-demand-analysis.git
Set-Location food-demand-analysis

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

New-Item -ItemType Directory -Force data\raw | Out-Null
# Place the four authorized source CSV files in data\raw\:
# train.csv, test.csv, fulfilment_center_info.csv, meal_info.csv

python -m jupyter lab
```

If PowerShell script activation is restricted, use the environment's executable directly, for example:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter lab
```

### macOS / Linux

```bash
git clone https://github.com/MohammedGazar2000/food-demand-analysis.git
cd food-demand-analysis

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

mkdir -p data/raw
# Place the four authorized source CSV files in data/raw/:
# train.csv, test.csv, fulfilment_center_info.csv, meal_info.csv

python -m jupyter lab
```

### Notebook Order

Open Jupyter from the repository root, select the project `.venv` Python kernel, and run notebooks in this order:

1. [`01_data_preparation.ipynb`](notebooks/01_data_preparation.ipynb) — validates and merges training and lookup data, then writes `data/processed/food_demand_clean.csv`.
2. [`02_data_analysis.ipynb`](notebooks/02_data_analysis.ipynb) — calculates KPIs and analyzes Q1–Q6 from the prepared dataset.
3. [`03_data_visualization.ipynb`](notebooks/03_data_visualization.ipynb) — validates and generates the eight figures under `reports/figures/`.

The notebooks use relative project paths and expect execution from the repository root (or its immediate notebook workflow). The preparation notebook does not load `test.csv`; the descriptive findings therefore do not include the hold-out/future test data. Do not edit the source CSVs in `data/raw/`. Reproduction is not possible without obtaining the original datasets through an authorized source. This README documents commands only; they have not been executed as part of this documentation change.

## AI-Assisted Development and Custom Skills

GitHub Copilot Agent supported project exploration, analytical documentation, and report preparation. `AGENTS.md` and the tracked `.github/instructions/` files define project-specific data-quality and reporting requirements. The project-authored custom skills in `.github/skills/` provide guidance for:

- **`demand-kpi-analysis`:** reproducible demand KPIs, discount and promotion rates, meal-level variability, and rankings that preserve missing-week distinctions.
- **`promotion-effect-analysis`:** separate email and homepage comparisons within meal-center groups, discount/overlap checks, statistical interpretation, and explicit limits on causal claims.

Find Skills was used to discover and review candidate skills. The [skill discovery record](docs/skills_discovery.md) documents the candidate assessments; the [skill testing record](docs/skills_testing.md) documents two positive activation tests and two negative tests recorded as provisional because execution traces were unavailable. Third-party skills installed locally are not represented as bundled or required repository content. AI-assisted outputs are not automatically correct: reported values are checked against saved notebook outputs and validation documents, and human review is required before business decisions.

## Reports and Documentation

- **[Full Arabic Business Analysis Report](docs/final_report.md)** — complete Arabic report, including Q1–Q6, recommendations, limitations, and conclusion.
- **[Arabic PDF report](reports/Sufra_Express_Final_Report_AR.pdf)** — published PDF report.
- **[Arabic Word report](reports/Sufra_Express_Final_Report_AR.docx)** — editable Word report.
- [Arabic report plan](docs/report_plan.md)
- [Data cleaning decisions](docs/cleaning_decisions.md)
- [Analysis validation](docs/analysis_validation.md)
- [Visualization validation](docs/visualization_validation.md)
- [Skill discovery and security review](docs/skills_discovery.md)
- [Custom skill activation testing](docs/skills_testing.md)
- [Project instructions](AGENTS.md)
- [Python data-quality instructions](.github/instructions/python-data-quality.instructions.md)
- [Reporting and evidence instructions](.github/instructions/reporting-evidence.instructions.md)
- [Python dependencies](requirements.txt)

## Limitations and Future Development

- Observational promotion and discount associations do not establish causation; meal, center, time, promotion overlap, and other factors may confound comparisons.
- Repeated observations affect inferential interpretation: conventional row-level correlation p-values do not account for all dependence, and fixed-effects regression remains an adjusted association rather than a causal estimate.
- The revenue proxy uses undocumented dataset price units and is not profit or confirmed accounting revenue.
- Demand volume does not measure operational efficiency, service quality, or profitability.
- Missing meal-week and meal-center-week observations are not confirmed zero demand; six meals have incomplete observed-week coverage.
- `op_area` units are undocumented, and city/region codes do not establish verified locations.
- Dataset-provided calendar dates have not been independently verified as historical dates.
- Costs, margins, inventory, supply, lead times, and service-level data are not available in the analyzed dataset.

Future work could validate date and geographic metadata, collect cost and inventory data, run controlled promotion and discount experiments, evaluate time-aware forecasts against simple baselines, and develop an inventory decision process after defining service and supply inputs. An experimental forecasting extension is now complete; expanded temporal testing and operational inventory optimization remain future work.

---

*No author, affiliation, instructor, license, build status, deployment status, coverage percentage, or machine-learning accuracy is stated because none is verified in the project artifacts.*

## Final Technical Validation

- [Date Reporting Validation](docs/date_reporting_validation.md)
- [Reproducibility Validation](docs/reproducibility_validation.md)
- [Final Technical Audit](docs/final_technical_audit.md)

The mandatory analysis tasks are complete.
The optional machine-learning and forecasting extension is complete, with its recorded limitations.

## Optional Machine Learning — Completed Extension

The objective is to support weekly purchasing by predicting orders per meal-center-period. The first 135 observed weeks (423,727 records) are training; the last ten (32,821 records, August 3–October 11, 2026) are the historical holdout. A ten-week internal validation window within training selects the RF configuration. All dates are supplied dataset labels.

| Model | MAE | RMSE | WAPE (%) | R² | Mean bias | MAE improvement (%) |
|---|---:|---:|---:|---:|---:|---:|
| RF Enhanced | 70.3703 | 137.2501 | 30.9590 | 0.7538 | +12.7161 | 36.2069 |
| RF Original | 75.4199 | 143.7790 | 33.1805 | 0.7298 | +14.3736 | 31.6294 |
| Baseline | 110.3103 | 214.2155 | 48.5303 | 0.4002 | +10.3161 | 0.0000 |
| Linear Regression | 124.8909 | 187.5117 | 54.9449 | 0.5404 | +23.7386 | -13.2178 |

**RF Enhanced** was selected on internal validation (MAE 86.36; 40 trees, depth 20, minimum leaf size 4, max_features=0.8, seed 4217). Its holdout MAE is 70.37, 36.21% below the recursive previous-week baseline. WAPE is 30.96%, R² is 0.7538, and mean bias is +12.72 orders per record. The holdout was examined during the initial comparison before tuning; no additional untouched independent test was conducted. The feature set uses available prices, promotions, calendar identifiers and meal/center attributes, not future actual demand.

![ML model comparison](reports/figures/09_ml_model_mae_comparison.png)

After refitting on all 456,548 historical records, the selected model predicts approximately **8,515,855 orders** across all **32,573** test.csv rows from October 12 to December 20, 2026. Weekly mean is approximately 851,585; peak is November 9–15 (989,927). These are forecasts conditional on the supplied inputs, not realized demand; future actual targets are unavailable.

![Future weekly forecast](reports/figures/14_ml_future_weekly_forecast.png)

- [Executed forecasting notebook](notebooks/04_demand_forecasting.ipynb)
- [ML validation, model configuration, metrics, forecast tables and limitations](docs/ml_validation.md)
- [Updated Arabic report (PDF)](reports/Sufra_Express_Final_Report_AR.pdf)
- [Updated full presentation (PPTX)](reports/Sufra_Express_Analysis_Expanded_AR.pptx)

### Reproduce the forecasting extension

With the activated project environment and the authorized raw CSVs present locally, run in order:

```text
python src/forecast_data.py
python src/forecast_baseline.py
python src/forecast_linear.py
python src/forecast_random_forest.py
python src/forecast_validation.py
python src/forecast_final_evaluation.py
python src/forecast_future.py
python src/forecast_charts.py
```

Then execute `notebooks/04_demand_forecasting.ipynb` using the project kernel. It summarizes and checks saved model outputs; it does not retrain. Detailed predictions and raw data stay under ignored `data/`. The first three notebooks and eight original figures remain the mandatory analysis; the fourth notebook and eight new figures cover the optional extension.

The project now includes 4 notebooks (80 executed code cells in total, based on the recorded local runs), 16 figures and the full Arabic report and presentation. Use forecasts as input to purchasing only after reconciling recipe requirements, inventory, lead times, shelf life, and service levels. Monitor bias and realized error versus baseline. No future accuracy or measured reduction in waste/cost is claimed.
