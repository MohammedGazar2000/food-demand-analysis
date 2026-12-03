# Data Preparation and Cleaning Decisions

## Dataset overview

The project analyzes weekly food-demand records alongside fulfillment-center and meal lookup data. The raw CSV files remain unchanged. `test.csv` was not loaded.

| Dataset | Original dimensions (rows, columns) | Role |
|---|---:|---|
| `train.csv` (`train`) | 456,548 × 11 | Weekly meal-center demand, prices, promotion flags, and order counts |
| `fulfilment_center_info.csv` (`centers`) | 77 × 5 | Fulfillment-center attributes |
| `meal_info.csv` (`meals`) | 51 × 3 | Meal category and cuisine attributes |

After integration, `df` contains 456,548 rows and 17 columns. The prepared `df_clean` contains 456,548 rows and 19 columns, including the two review flags described below.

## Merge methodology and validation

The training data was left-joined to `centers` on `center_id`, then left-joined to `meals` on `meal_id`. Both merges used `validate="many_to_one"`. The lookup keys were unique, and no merge keys were missing.

| Stage | Rows | Total `num_orders` |
|---|---:|---:|
| Original `train` | 456,548 | 119,557,485 |
| After center merge | 456,548 | 119,557,485 |
| After meal merge (`df`) | 456,548 | 119,557,485 |

No center or meal IDs were unmatched. Both merges preserved the original row count and total orders.

## Cleaning decisions

Percentages below are based on 456,548 records unless the affected-count column explicitly identifies another unit and denominator. Weekly coverage gaps are **absent weekly slots**, not deleted or otherwise affected records.

| Data quality issue | Affected count (unit) | Percentage | Decision taken | Justification | Notebook reference |
|---|---:|---:|---|---|---|
| Missing values | 0 missing cells; 0 records | 0.00% of records | No imputation | The assessment found no missing values in the 17 merged columns. | [Data Quality Assessment](../notebooks/01_data_preparation.ipynb) |
| Duplicate records | 0 full duplicate rows; 0 repeated IDs; 0 duplicate composite-key records | 0.00% | No records removed | No full-row, `id`, or (`week`, `center_id`, `meal_id`) duplicates were found. | [Data Quality Assessment](../notebooks/01_data_preparation.ipynb) |
| Price anomalies (`checkout_price > base_price`) | 116,101 records | 25.43% | Retain and mark `price_anomaly`; do not replace or cap prices | The comparison can reflect pricing behavior and is not, by itself, a confirmed data error. | [Data Quality Assessment and Data Cleaning Decisions](../notebooks/01_data_preparation.ipynb) |
| Zero and negative prices | 0 records with a zero price; 0 with a negative price | 0.00% | No price correction | Neither `checkout_price` nor `base_price` was zero or negative. | [Data Quality Assessment](../notebooks/01_data_preparation.ipynb) |
| Demand outliers | 32,937 potential outlier records | 7.21% | Retain and mark `demand_outlier`; do not remove or cap | IQR thresholds were Q1 = 54, Q3 = 324, IQR = 270, lower bound = -351, and upper bound = 729. A high order count is not assumed to be erroneous. | [Data Quality Assessment and Data Cleaning Decisions](../notebooks/01_data_preparation.ipynb) |
| Zero and negative orders | 0 zero-order records; 0 negative-order records | 0.00% | No order-count correction | No zero or negative `num_orders` values were observed. | [Data Quality Assessment](../notebooks/01_data_preparation.ipynb) |
| Missing meal-week records | 13 absent meal-week slots out of 7,186 expected slots within each meal's observed span; 3 of 51 meals had gaps | 0.18% of meal-week slots | Do not impute | A slot with no row is not a zero-order record, and the data does not establish that each meal was available for every week. | [Data Quality Assessment](../notebooks/01_data_preparation.ipynb) |
| Missing meal-center-week records | 40,548 absent meal-center-week slots out of 497,096 expected slots within each combination's observed span; 2,129 of 3,597 combinations had gaps | 8.16% of combination-week slots | Do not impute or treat as zero demand | These counts describe absent slots, not existing rows or confirmed errors. Availability is not established by the dataset. | [Data Quality Assessment](../notebooks/01_data_preparation.ipynb) |
| Promotion flag validation | 0 invalid records; both flags contained only 0 and 1 | 0.00% | Preserve the flags | `emailer_for_promotion` and `homepage_featured` passed the 0/1 check. | [Data Quality Assessment and Data Cleaning Decisions](../notebooks/01_data_preparation.ipynb) |
| Date-label consistency | 0 unparseable records; 0 start-after-end records; 0 records in weeks with inconsistent boundaries | 0.00% | Retain `week_start` and `week_end` as unverified labels; use `week` as the primary time variable | Parsing and internal consistency checks do not certify that the labels are verified real-world dates. | [Data Quality Assessment and Data Cleaning Decisions](../notebooks/01_data_preparation.ipynb) |
| Final cleaning validation | 0 records removed; original columns and values unchanged | 0.00% removed | Keep all 456,548 records and original values; add two boolean review flags | Row counts and total orders remained 456,548 and 119,557,485. `price_anomaly` was true for 116,101 rows; `demand_outlier` was true for 32,937 rows. | [Data Cleaning Decisions](../notebooks/01_data_preparation.ipynb) |

## Data quality limitations

- Weekly gaps are counted only within each meal's or meal-center combination's observed span. The data cannot establish intended availability before or after that span, or explain a gap within it.
- An absent meal-week or combination-week slot is not equivalent to an observed row with zero demand.
- IQR outliers are candidates for review, not confirmed errors. Large demand values were retained.
- A checkout price above base price is a comparison result, not proof of an invalid price.
- `week_start` and `week_end` were checked for parseability, order, and consistency within each `week`; they were not verified against an external calendar.
- The analysis covers the training data and lookup tables only. `test.csv` was not loaded.
