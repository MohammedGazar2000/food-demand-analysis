# Machine Learning and Demand Forecasting Validation

## Scope and evidence

Optional extension of the completed six mandatory Sufra Express tasks, implemented on the `machine-learning` branch based on `23ce419`. The original analysis, source notebooks 01–03, and original eight figures were not modified during the forecasting workflow. This document records the actual user-executed results, not the earlier independent prototype. The new report and presentation intentionally replace the previously approved binary deliverables after the mandatory audit.

Source: eight forecasting scripts, saved aggregate CSV/JSON results, the executed [forecast notebook](../notebooks/04_demand_forecasting.ipynb), and eight new figures. The documentation update checked these uploaded artifacts, did not retrain models, and did not inspect individual row-level predictions, which were not included in the results package. All checks reported by the local workflow are distinguished from checks made during the documentation update below.

Local environment reported: Python 3.15.2, pandas 3.1.2, NumPy 2.5.5, scikit-learn 1.9.1; versions are evidence of this run, not a guaranteed compatibility range.

## Temporal protocol

| Dataset | Calendar labels | Records | Observed weeks |
|---|---|---:|---:|
| Inner training | 2024-01-01 to 2026-05-24 | 390,907 | 125 |
| Internal validation | 2026-05-25 to 2026-08-02 | 32,820 | 10 |
| Training for holdout evaluation (first two rows combined) | 2024-01-01 to 2026-08-02 | 423,727 | 135 |
| Historical holdout | 2026-08-03 to 2026-10-11 | 32,821 | 10 |
| Final fit for future forecasting | 2024-01-01 to 2026-10-11 | 456,548 | 145 |
| Supplied future test.csv | 2026-10-12 to 2026-12-20 | 32,573 | 10 |

Dates are supplied dataset labels, not independently authenticated historical dates. The internal validation is a subset of the training period. The historical holdout was already examined during the initial model comparison; the final hyperparameter choice used only the internal validation, but the reported holdout is not a completely untouched independent test after selection.

## Features and models

Seven numerical features: week, checkout_price, base_price, discount_pct, op_area, emailer_for_promotion, homepage_featured. Seven categorical features: meal_id, center_id, category, cuisine, center_type, city_code, region_code. Target: num_orders. No target-derived demand_outlier flag or row ID is used as a feature. Features are available in the supplied future input; future price and promotion information is assumed known. Fitted preprocessing uses training data only.

- Baseline: previous calendar week for a meal-center pair, otherwise latest available pair demand, meal mean or global mean from history. Recursively uses predictions, not actual holdout orders, across the ten-week horizon. The baseline holdout source counts were 31,245 previous-week values (actual at the origin or earlier predictions), 1,575 last available, 1 meal mean, 0 global mean.
- Linear Regression: standard-scaled numeric and one-hot categorical features, with nonnegative clipping of predictions.
- RF Original: ordinal categorical encoding and 40 trees, max_depth=16, min_samples_leaf=6, max_features=0.8, random_state=4217, n_jobs=2.
- RF Enhanced: same setup except max_depth=20 and min_samples_leaf=4. Only two RF configurations on one internal validation window were explored.

MAE (orders per record) is the primary metric; RMSE emphasizes larger errors; WAPE is sum absolute error divided by sum actual demand; R² is a regression score, not classification accuracy; mean bias is mean predicted minus actual.

## Internal validation results

| Model | Validation MAE | RMSE | WAPE (%) | R² | Mean bias |
|---|---:|---:|---:|---:|---:|
| RF_Enhanced | 86.3612 | 212.3062 | 32.7949 | 0.7457 | -11.6129 |
| RF_Original | 90.1431 | 216.6015 | 34.2310 | 0.7353 | -8.2122 |
| Baseline | 137.3443 | 357.9461 | 52.1552 | 0.2771 | -33.4807 |
| Linear Regression | 143.6722 | 299.5803 | 54.5582 | 0.4936 | +10.0771 |

Selected RF Enhanced by minimum validation MAE (86.3612). Improvement over RF Original on this validation window is approximately 4.20%; improvement over baseline is approximately 37.12%.

## Historical holdout results

| Model | MAE | RMSE | WAPE (%) | R² | Mean bias | MAE improvement (%) |
|---|---:|---:|---:|---:|---:|---:|
| RF Enhanced | 70.3703 | 137.2501 | 30.9590 | 0.7538 | +12.7161 | 36.2069 |
| RF Original | 75.4199 | 143.7790 | 33.1805 | 0.7298 | +14.3736 | 31.6294 |
| Baseline | 110.3103 | 214.2155 | 48.5303 | 0.4002 | +10.3161 | 0.0000 |
| Linear Regression | 124.8909 | 187.5117 | 54.9449 | 0.5404 | +23.7386 | -13.2178 |

All methods were evaluated on the same 32,821 record IDs and targets. The selected model was refitted on the 135-week training partition. MAE improvement is `(baseline MAE - model MAE) / baseline MAE × 100`; negative values mean worse performance. RF Enhanced reduces MAE by 36.2069%, not a measured reduction in waste or purchasing costs. Positive mean bias (12.7161 orders per record) indicates overprediction on average. Linear Regression improves RMSE and R² compared with baseline but worsens primary MAE.

### Feature importance (evaluated RF Enhanced)

| Feature | Importance (%) |
|---|---:|
| checkout_price | 16.7102 |
| category | 15.3497 |
| op_area | 10.5507 |
| homepage_featured | 8.6231 |
| base_price | 7.5825 |
| discount_pct | 7.1731 |
| meal_id | 7.1291 |
| cuisine | 5.7308 |
| emailer_for_promotion | 5.0385 |
| week | 4.8768 |
| center_id | 4.7803 |
| city_code | 3.1119 |
| region_code | 1.9618 |
| center_type | 1.3814 |

These are impurity-based tree importances, not causal effects or independent evidence of price elasticity. Correlated variables and ordinal categorical encoding affect interpretation.

## Future forecast

RF Enhanced was refitted on all 456,548 labeled historical records. Predictions cover all 32,573 future IDs in source order across ten supplied calendar periods. Total predicted orders: 8,515,854.930162 (approximately 8,515,855). Mean weekly predicted demand: 851,585.493016. Peak: 2026-11-09 to 2026-11-15 (989,927); low: 2026-10-12 to 2026-10-18 (696,896). The individual rows are local-only. The future file has no actual target, so future accuracy cannot be computed.

| Start | End | Predicted orders (rounded) | Records |
|---|---|---:|---:|
| 2026-10-12 | 2026-10-18 | 696,896 | 3,240 |
| 2026-10-19 | 2026-10-25 | 836,370 | 3,271 |
| 2026-10-26 | 2026-11-01 | 728,645 | 3,332 |
| 2026-11-02 | 2026-11-08 | 754,607 | 3,313 |
| 2026-11-09 | 2026-11-15 | 989,927 | 3,277 |
| 2026-11-16 | 2026-11-22 | 964,718 | 3,224 |
| 2026-11-23 | 2026-11-29 | 976,392 | 3,242 |
| 2026-11-30 | 2026-12-06 | 924,645 | 3,268 |
| 2026-12-07 | 2026-12-13 | 826,440 | 3,228 |
| 2026-12-14 | 2026-12-20 | 817,215 | 3,178 |

The sum of displayed rounded values may differ slightly from the unrounded total.

| Category | Forecast orders (rounded) | Share (%) |
|---|---:|---:|
| Beverages | 2,572,012 | 30.20 |
| Rice Bowl | 1,792,530 | 21.05 |
| Sandwich | 1,542,221 | 18.11 |
| Salad | 656,108 | 7.70 |
| Pizza | 490,769 | 5.76 |
| Other Snacks | 320,775 | 3.77 |
| Extras | 270,790 | 3.18 |
| Starters | 204,966 | 2.41 |
| Desert | 167,071 | 1.96 |
| Seafood | 129,858 | 1.52 |
| Pasta | 112,544 | 1.32 |
| Soup | 105,946 | 1.24 |
| Fish | 105,805 | 1.24 |
| Biryani | 44,459 | 0.52 |

Top five categories account for 82.83% of forecast orders. Center-type totals from the executed notebook: TYPE_A 4,806,039.71 (56.44%), TYPE_B 2,184,325.33 (25.65%), TYPE_C 1,525,489.90 (17.91%); the values are rounded to two decimals.

## Figures

- [09_ml_model_mae_comparison](../reports/figures/09_ml_model_mae_comparison.png)
- [10_ml_validation_comparison](../reports/figures/10_ml_validation_comparison.png)
- [11_ml_actual_vs_predicted](../reports/figures/11_ml_actual_vs_predicted.png)
- [12_ml_weekly_error](../reports/figures/12_ml_weekly_error.png)
- [13_ml_feature_importance](../reports/figures/13_ml_feature_importance.png)
- [14_ml_future_weekly_forecast](../reports/figures/14_ml_future_weekly_forecast.png)
- [15_ml_future_category_forecast](../reports/figures/15_ml_future_category_forecast.png)
- [16_ml_future_center_type_forecast](../reports/figures/16_ml_future_center_type_forecast.png)

## Validation checklist

| Check | Status / evidence |
|---|---|
| Source scripts syntax and project-specific marker/seed | PASS: eight uploaded scripts parsed by AST; marker and seed present |
| Temporal split and training/test separation | PASS reported by local execution and checked against recorded split outputs |
| Internal validation selection | PASS: minimum validation MAE corresponds to saved selected configuration |
| Holdout row alignment, actual target equality, nonnegative predictions | PASS reported by local evaluation code and outputs; individual prediction rows not included in uploaded results package |
| MAE comparison and improvement | PASS: saved JSON/CSV and notebook output reconciled; relative improvement recomputed |
| Future coverage, IDs in original order, no missing/negative predictions | PASS reported by executed notebook; detailed rows not independently checked in documentation update |
| Weekly and category totals | PASS: aggregate CSVs match unrounded total; 10 periods and 32,573 records |
| Center-type totals | PASS within rounding: executed notebook reports totals consistent with overall forecast |
| Feature importance | PASS: saved importances sum to 1 |
| Notebook | PASS: uploaded notebook valid, seven executed code cells, no recorded errors |
| New figures | PASS: eight uploaded PNGs, visual review and size/resolution checks |
| Future accuracy | NOT AVAILABLE: no future labels |
| Historical raw file integrity before earlier execution | NOT VERIFIED: missing historical raw SHA-256 baseline; unchanged limitation |
| Local notebook warnings | ZMQ selector-thread warning and unencrypted TCP kernel warning were reported; execution succeeded. Avoid exposing the local kernel to untrusted networks. |
| Repository final staged-set and remote sync | NOT VERIFIED in documentation update; perform on user's computer before publication |

## Reproducibility

From the repository root, with the authorized four raw datasets placed in the ignored data/raw directory and the project's Python environment activated:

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

Then run `python -m jupyter nbconvert --to notebook --execute notebooks/04_demand_forecasting.ipynb --inplace --ExecutePreprocessor.timeout=600 --ExecutePreprocessor.kernel_name=python3`. The last notebook summarizes and validates the saved outputs rather than retraining. The user ran the scripts sequentially. The original descriptive notebooks remain reproducible using the earlier instructions.

Do not track raw/processed data, the local ZIP, prediction-level CSVs, environments, caches or third-party skill installations. Only the scripts, executed summary notebook, aggregate documentation, figures and approved reports/presentation belong in the public project.

## Operational recommendations and limits

Use forecasts as one input to weekly purchasing: convert forecast meal volumes into recipe-level ingredient requirements, review usable inventory, scheduled receipts, shelf life and supplier lead times, and set safety stock only with adequate service and uncertainty information. Prioritize high-demand/high-variability meals and the forecast-leading categories. Compare forecast versus actual by meal/center and horizon; monitor MAE, WAPE, bias, waste and stockouts. The positive historical bias warrants review but does not justify a fixed subtraction without calibration. No actual waste, cost saving, service improvement or future forecasting accuracy was measured. Dates and geographic identifiers are not independently authenticated. No operational inventory system is implemented.
