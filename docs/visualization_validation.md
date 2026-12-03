# Task 4 Visualization Validation

**Audit date:** 2026-12-03
**Notebook:** [03_data_visualization.ipynb](../notebooks/03_data_visualization.ipynb)
**Dataset-provided dates:** Jan 01, 2024 to Oct 11, 2026. These are validated date labels in the prepared dataset, not dates independently confirmed against an external calendar.

## Objective and visual system

Task 4 summarizes weekly demand, category and meal concentration, fulfillment-center performance, promotion comparisons, discount-demand patterns, and meal-level demand variability. The eight charts reconcile to the executed Q1–Q6 analyses without changing their definitions or eligibility rules.

All figures use DejaVu Sans, a light background, primary navy (`#142D4E`), secondary teal (`#0D9488`), highlight amber (`#F59E0B`), warning red (`#DC2626`), and muted gray. Red is reserved for incomplete-coverage markers; additional colors distinguish the inventory quadrants. Source notes consistently use the project identity, **Sufra Express — Food Demand Analysis**, and identify the actual data source. Date labels are generated from the validated `week_start` and `week_end` values.

## Figure findings and export details

| Figure | Question answered and chart | Explicit axes and units | Verified finding | Data source and method | Export |
|---|---|---|---|---|---|
| [01_weekly_demand.png](../reports/figures/01_weekly_demand.png) | How did weekly demand vary over the 145 observed weeks? Date-based time-series line chart with a trailing four-week average and overall-mean reference. | X: Week Start Date (dataset-provided dates); Y: Total Weekly Orders (orders). | Total demand reconciles to 119,557,485 orders. The peak was 1,303,457 orders for Nov 25, 2024 to Dec 01, 2024; the minimum was 380,065 for Mar 03, 2025 to Mar 09, 2025. The displayed overall weekly mean is 824,534 orders. | Prepared dataset `data/processed/food_demand_clean.csv`; weekly totals retain week IDs internally and use validated dataset date boundaries for display. | 3900 × 2100 px; 300 DPI |
| [02_category_pareto.png](../reports/figures/02_category_pareto.png) | How concentrated is demand across food categories? Pareto bars with cumulative-demand line and 80% reference. | X: Food Category (category); left Y: Total Orders (millions of orders); right Y: Cumulative Demand (%). | Beverages leads with 40,480,525 orders (33.86%). Five of 14 categories reach 81.40%; Pizza is the category that crosses 80%. The top three categories account for 66.07%, so the data does not show a strict 80/20 split. | Prepared dataset; orders are aggregated by category and sorted by total demand. | 3900 × 2100 px; 300 DPI |
| [03_meal_pareto.png](../reports/figures/03_meal_pareto.png) | How concentrated is demand across meals? Ranked Pareto bars with cumulative-demand line and 80% reference. | X: Meal ID ranked by total demand (meal ID); left Y: Total Orders (millions of orders); right Y: Cumulative Demand (%). | Twenty-two of 51 meals account for 81.18% of demand; meal 1558 crosses 80%. Meal 2290 leads with 9,770,303 orders (8.17%). The top 11 meals account for 56.93%, not a strict 80/20 split. | Prepared dataset; orders are aggregated by meal ID, with its prepared category and cuisine labels. | 5400 × 2400 px; 300 DPI |
| [04_center_performance.png](../reports/figures/04_center_performance.png) | Which centers have the highest and lowest total demand? Ranked horizontal bars for the top 10 and bottom 5 centers, with an all-center mean reference. | X: Total Orders (millions of orders); shared Y: Fulfillment Center ID (ID, with center type shown). | Center 13 (TYPE_B) leads with 4,296,545 orders; center 91 (TYPE_C) has 425,160. The ratio is 10.11×. The reference mean is 1,552,695 orders across all 77 centers. | Prepared dataset; total orders and observed center-week means are aggregated without filling absent center-week combinations. Coded city and region identifiers are not interpreted geographically. | 4127 × 2980 px; 300 DPI |
| [05_center_type_comparison.png](../reports/figures/05_center_type_comparison.png) | How do total demand and average demand per center differ by center type? Two-panel bar comparison. | Panel A: X: Center Type (category); Y: Total Orders (millions of orders). Panel B: X: Center Type (category); Y: Average Total Orders per Center (millions of orders per center). | TYPE_A has the most total demand: 68,978,517 orders (57.69%) across 43 centers. TYPE_B has the highest average: 1,999,738.20 orders per center across 15 centers. | Prepared center summary; panel B divides each type’s total orders by its unique center count. Weekly metrics use observed center-week records. | 4611 × 2429 px; 300 DPI |
| [06_promotion_analysis.png](../reports/figures/06_promotion_analysis.png) | What demand differences appear in matched promotion comparisons and the restricted sensitivity analysis? Grouped bars. | X: Promotion Type (category); Y: Relative Demand Difference (%). | Full matched differences are 165.04% for email and 152.54% for homepage featuring. Restricted sensitivity differences are 37.23% and 33.77%, respectively. Full matched groups: email 2,830/3,597 and homepage 2,928/3,597. Sensitivity matched/complete strata: email 1,016/5,033 (20.19%) and homepage 2,123/5,131 (41.38%). | Raw training data; matched comparisons and sensitivity rules reproduce and reconcile to saved Q4 results. The restricted sensitivity holds other-promotion status constant and applies the original discount-gap caliper. | 4002 × 2429 px; 300 DPI |
| [07_discount_demand.png](../reports/figures/07_discount_demand.png) | How does mean record-level demand vary across the Q5 discount bands? Ordered bar chart with record counts and a record-weighted mean reference. | X: Discount Range (%); Y: Mean Orders per Record (orders). | Segment means are 226.70 for negative discounts, 207.54 at zero, 219.73 for >0–5%, 373.04 for >5–10%, 346.47 for >10–20%, 353.25 for >20–30%, and 520.62 for >30%. Overall Pearson r = 0.205188; Spearman ρ = 0.121813. The segment pattern is not monotonic. | Prepared dataset and executed Q5 results; the seven original discount intervals and eligibility rules are retained. The overall mean is weighted across eligible records (261.872760 orders per record), not averaged across segment means. | 4349 × 2599 px; 300 DPI |
| [08_inventory_priority.png](../reports/figures/08_inventory_priority.png) | How do meal-level mean demand and relative variability compare? Median-threshold scatter plot with four quadrants and coverage markers. | X: Mean Weekly Demand (orders); Y: Coefficient of Variation (CV, %). | Median thresholds are 10,273.662 orders and 45.9784% CV. High/high: 14 meals, 58,881,135 orders (49.2492%); high/low: 12, 44,539,754 (37.2538%); low/high: 12, 8,644,891 (7.2307%); low/low: 13, 7,491,705 (6.2662%). | Raw training data aggregated to observed meal-week demand before calculating sample CV (`ddof=1`); `meal_info.csv` adds category and cuisine labels. Absent meal-weeks are not imputed. | 4991 × 3146 px; 300 DPI |

## Limitations

- Promotion and discount comparisons are observational: association does not establish causation. Promotion overlap, meal and center mix, time, and unmeasured factors may contribute to observed differences.
- Center demand volume is not a measure of operational efficiency or profitability.
- Revenue in Q5 is a dataset-price-unit proxy. Currency, costs, and margins are not documented; it is not profit.
- Negative discounts are preserved and represent checkout prices above base prices.
- Missing meal-week and center-week combinations are not zero demand. Six of 51 meals have incomplete observed-week coverage; two appear in the overall top-ten CV ranking, and the full and complete-only top-ten CV lists overlap by eight meals.
- CV describes relative observed-week demand variability, not forecast error. Inventory quadrants use dataset medians, not operational targets. Exact safety-stock recommendations require lead-time, service-level, and supply information.
- Dataset-provided dates are displayed as labels and were not independently verified as historical dates.

## Corrections made during this audit

- Standardized the palette, typography, light background, gridlines, legend framing, and branded source-note format.
- Changed date-range subtitles and weekly extreme annotations to consistent human-readable dates. Figure 01 uses actual `week_start` dates on its x-axis; week IDs remain available for validation.
- Added the shared **Fulfillment Center ID** vertical label to Figure 04.
- Kept both Pareto secondary axes explicitly labeled **Cumulative Demand (%)** and verified zero-based bar axes.
- Updated Figure 06’s export path to `06_promotion_analysis.png`; after validating the replacement, removed the obsolete `06_promotion_demand_comparison.png`.
- Clarified Figure 08’s median-boundary title and repositioned a meal annotation to eliminate overlap.
- Kept all analytical definitions and findings unchanged.

## Validation results

### Automated verification

- `nbformat` validation and Python AST parsing passed for [03_data_visualization.ipynb](../notebooks/03_data_visualization.ipynb).
- The complete notebook executed in `.venv`: **23 code cells, zero execution errors**. Existing Q1–Q6 reconciliation checks passed.
- All eight final PNGs are valid, have 300 DPI metadata, and are embedded/displayed by their generating cells.
- Exactly eight PNG files remain in `reports/figures/`; the obsolete Figure 06 filename is absent.
- Figure 01’s validated date range is generated from `week_start` and `week_end`; Figure 02 and Figure 03 secondary axes use the required cumulative-demand label.
- `RANDOM_STATE = 4217` and `# fda-2026` remain in the notebook setup.
- No source-row previews, personal absolute paths, or common credential patterns were found in published notebook content. Project paths are relative.
- SHA-256 checks matched all seven protected baselines: four raw datasets, the processed dataset, and the previous two notebooks. No Task 2 or Task 3 notebook was modified.
- `data/` and `.venv/` remain Git-ignored.

Protected SHA-256 fingerprints:

| Protected file | SHA-256 |
|---|---|
| `data/raw/train.csv` | `4340f583f1ec96d823ab1309066cfd122c631332105532c5c6fa24a899777e3f` |
| `data/raw/test.csv` | `20feddbd9c7821e5388270b600efc329035f2d63f6c2e03a52330d8d3f17f458` |
| `data/raw/fulfilment_center_info.csv` | `c874f74fa392b2c4dd24a167f32a5bee68a444b8bf151acf295cd5d66aa0517f` |
| `data/raw/meal_info.csv` | `9d8045af391c492f531c928d7f3d58581c80d0594776d1f4e53c8b29bbff8f75` |
| `data/processed/food_demand_clean.csv` | `2e22462ff227ee4fff63abd15bb5f79662e1f8627d74964f7986a92ed0f6bfdf` |
| `notebooks/01_data_preparation.ipynb` | `009794599c3fd7be303053b1d70c7a6db0f8e8c67a791312f331159ce1f58731` |
| `notebooks/02_data_analysis.ipynb` | `03130a328d927182a017891ec172b77576f99feb23c51fd5b07b7e318168272b` |

### Visual inspection

All eight exported images were opened and visually inspected. Axis labels and units, date labels, annotations, legends, business takeaways, and branded source notes were legible and inside the image bounds. Figure 02’s source note was split across two lines after inspection; Figure 08’s overlapping meal annotation was repositioned. No further clipping or overlap was observed.

## Remaining warnings and status

Notebook execution emitted non-fatal Windows Proactor/ZMQ and local TCP kernel-encryption warnings. They did not affect execution or exported figures. No analytical discrepancies or unresolved visualization issues remain.

**Audit status: PASS.** No commit or push was made.
