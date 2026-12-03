---
name: demand-kpi-analysis
description: Activate for food-demand KPI analysis involving total orders, average weekly demand, revenue, discounts, promotion rates, and coefficient of variation by meal and week. Use for meal ranking by demand volume and variability. Do not activate for promotion-effect significance testing or unrelated demand tasks.
---

# Demand KPI Analysis

## Purpose

Calculate reproducible, meal-level demand KPIs from the food-demand training data. The skill combines demand volume and variability rankings while preserving missing-week distinctions and preventing invalid calculations from missing values or zero denominators.

## Activation Conditions

Activate this skill when the user requests:

- Total orders
- Average weekly demand
- Revenue based on `checkout_price` and `num_orders`
- Average discount
- Email promotion rate
- Homepage feature rate
- Overall promotion rate
- Demand variability
- A coefficient-of-variation ranking
- Ranking meals using demand volume and variability together

Do not activate this skill for:

- Statistical promotion-effect comparisons between promoted and unpromoted groups
- Forecast modeling or inventory optimization
- Unrelated demand tasks that do not request KPI calculation or meal ranking

Use the promotion-effect-analysis skill instead when the requested task compares promotion effects for the same meal and center.

## Required Inputs

Use `data/raw/train.csv` for the primary calculations.

Required columns:

- `meal_id`
- `week`
- `num_orders`
- `base_price`
- `checkout_price`
- `emailer_for_promotion`
- `homepage_featured`

Optional `meal_info.csv` and `fulfilment_center_info.csv` may be used only for descriptive labels or context after the KPI calculations. They must not change order totals or demand variability.

## Data Validation

Before calculation:

- Never modify files inside `data/raw/`.
- Confirm that all required columns exist.
- Verify column data types.
- Document missing-value counts and row counts.
- Print the row count before and after every merge or deletion.
- Verify that the total number of orders remains unchanged after merging.
- Validate that promotion flags contain only `0`, `1`, and documented missing values.
- Confirm that `week` values are valid and unique.
- Confirm that `meal_id` values are valid.
- Do not infer that an absent meal-week observation means demand was zero.
- Do not automatically add missing meal-week combinations to the dataset.

## Missing-Value Rules

Apply the following rules explicitly and report the excluded or imputed values:

- Exclude missing `num_orders` values from order and revenue calculations unless the project has an explicitly documented valid missing-value policy.
- Exclude missing `checkout_price` values from revenue calculations.
- Exclude missing `base_price` or zero `base_price` values from discount calculations.
- Exclude missing promotion flags from the corresponding promotion-rate denominator.
- Exclude missing `meal_id` or `week` values from meal-week aggregation.
- Never convert unknown missing values to zero.
- Use `0` only for a genuine promotion flag value of `0`, a genuine order count of `0`, or a documented aggregation of observed rows.

If a meal-week group has no observed rows, do not create a row. If a week is missing because no records were observed, exclude it from the meal's observed-week demand series. State this distinction in the output.

## Formulas

### Total Orders

For the dataset or selected meal:

`total_orders = sum(num_orders)`

### Average Weekly Demand

First aggregate orders by `meal_id` and `week`:

`meal_week_orders = sum(num_orders) for each meal_id, week`

Then, for each meal:

`average_weekly_demand = mean(meal_week_orders values for observed meal-week groups)`

Missing meal-week combinations are not included as observations and are not assumed to equal zero.

### Total Revenue

`row_revenue = checkout_price * num_orders`

For the dataset or selected meal:

`total_revenue = sum(row_revenue)`

Missing `checkout_price` or `num_orders` values are excluded from that calculation. Revenue should not be treated as negative unless the source data contains negative valid prices.

### Average Discount

For each valid row:

`discount = (base_price - checkout_price) / base_price`

The average discount may be calculated as:

`average_discount = mean(valid row-level discount values)`

Alternatively, if the project explicitly defines an aggregate ratio, retain both interpretations and label them clearly. Do not divide by a zero or missing `base_price`.

### Email Promotion Rate

For observed valid email-promotion flags:

`email_promotion_rate = sum(emailer_for_promotion == 1) / count(non-missing emailer_for_promotion)`

Report the result as both a proportion and percentage.

### Homepage Feature Rate

For observed valid homepage-promotion flags:

`homepage_feature_rate = sum(homepage_featured == 1) / count(non-missing homepage_featured)`

Report the result as both a proportion and percentage.

### Overall Promotion Rate

`overall_promotion = emailer_for_promotion == 1 OR homepage_featured == 1`

For observed rows with at least one valid promotion flag:

`overall_promotion_rate = count(overall_promotion == 1) / count(rows with at least one valid promotion flag)`

If all promotion fields are missing for a row, exclude that row from the denominator. Do not treat a missing false value as zero.

When one promotion flag is missing and the other is explicitly zero or one, apply the rule for the known flag and document the denominator. Do not combine email and homepage promotion into a meal-wide adjustment.

### Coefficient of Variation

Aggregate first:

`meal_week_orders = sum(num_orders) for each meal_id, week`

For each meal:

`demand_variability = standard_deviation(meal_week_orders) / average_weekly_demand`

Use the sample or population standard deviation consistently and state the choice. If the meal has fewer than two observed meal-week groups, coefficient of variation is undefined.

Handle zero denominators:

- If `average_weekly_demand == 0`, set coefficient of variation to missing or `NaN`, and label it undefined.
- Never divide by zero.
- Report whether the meal had observed but zero-demand meal-week groups and whether it had missing meal-week observations.

Use sample standard deviation when the meal-week observations are treated as a sample. Use population standard deviation only when the observed meal-week values are explicitly treated as the full population.

## Ranking Meals

Rank meals using both demand volume and variability.

The recommended transparent method is:

1. Rank meals by `total_orders` descending.
2. Exclude meals with undefined coefficient of variation from variability ranking.
3. Rank meals by coefficient of variation ascending when lower variability is preferred.
4. Compute a combined rank by summing or averaging the volume and variability ranks.
5. Rank meals by the resulting combined rank ascending.

If the requested ranking prioritizes volume rather than stability, define and report the volume-to-variability weighting. Do not present a combined score as objective if weights are not documented.

State whether the meal ranking includes:

- Total orders
- Average weekly demand
- Coefficient of variation
- The sample size of observed meal-week groups
- Missing or undefined variability status

## Assumptions

- One `meal_id` represents a meal category or product consistently across weeks.
- `num_orders` is a valid observed demand count.
- `week` is an observed time index rather than evidence of a complete observation grid.
- Missing meal-week combinations do not imply zero demand.
- Valid discount calculations require positive `base_price`.
- Promotion rates use observed, non-missing promotion flags.
- Order aggregation and revenue aggregation use only valid source rows.
- Revenue is a derived dataset KPI, not accounting revenue, unless further rules are supplied.

## Validation Checks

- Recalculate total orders on raw and aggregated data and compare totals.
- Verify `meal_week_orders` sums to the overall observed `num_orders` total.
- Confirm every aggregate row corresponds to an observed `meal_id` and `week`.
- Verify that no missing meal-week combination was inserted as a zero.
- Verify every coefficient-of-variation denominator is non-zero.
- Verify promotion-rate denominators contain no missing flags unless the fallback rule is documented.
- Verify average discount denominators are positive and non-missing.
- Print row counts before and after merges or deletions.
- Verify that no raw dataset file is written or modified.
- Document every cleaning or aggregation decision in the notebook.

## Expected Outputs

Provide:

- Overall KPI summary
- Meal-level KPI table
- Observed meal-week demand table
- `total_orders`
- `average_weekly_demand`
- `total_revenue`
- `average_discount`
- `email_promotion_rate`
- `homepage_feature_rate`
- `overall_promotion_rate`
- `coefficient_of_variation`
- Demand volume ranking
- Variability ranking
- Combined ranking
- Missing-value and zero-denominator audit
- Sample size for each meal's weekly observations
- Assumptions and limitations

Charts must use insight-driven titles and be saved as PNG files in `reports/figures/` when visual output is requested.

## Limitations

- The data is observational and the KPIs describe recorded demand and prices.
- Missing meal-week observations may reflect absence in the source, not zero demand.
- Promotion overlap can affect promotion-rate interpretation.
- Discounts may vary across meals and weeks.
- Revenue uses recorded checkout prices and does not include taxes, costs, refunds, or profit.
- Revenue and demand do not establish causal relationships.
- Coefficient of variation depends on observed weeks and is sensitive to short series and outliers.
- Ranking by volume and variability requires an explicit preference or weighting.
- Changing the missing-value or standard-deviation convention changes results.
