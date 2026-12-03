---
name: promotion-effect-analysis
description: Activate for promotional-demand analysis when the user requests email promotion, homepage featuring, or statistical comparison of orders by promotion status. Use for paired meal-center comparisons involving emailer_for_promotion or homepage_featured, including average orders, differences, percentage effects, discount confounding, and hypothesis testing. Do not activate for unrelated food-demand tasks.
---

# Promotion Effect Analysis

## Purpose

Analyze whether email promotions or homepage featuring are associated with differences in demand for the same meal and fulfillment center. This skill supports descriptive comparisons and inferential testing while explicitly separating association from causation.

## Activation Conditions

Activate this skill when the user asks to:

- Analyze `emailer_for_promotion`
- Analyze `homepage_featured`
- Compare promoted versus unpromoted demand
- Measure email or homepage promotion effects
- Perform statistical comparisons of promotional demand
- Study whether promotions are associated with order differences for specific meals and fulfillment centers

Do not activate this skill for unrelated tasks, including general demand forecasting, inventory prediction, menu recommendations, or report tasks that do not involve promotion status comparisons.

## Required Inputs

Use the following project data:

- `data/raw/train.csv`
- `data/raw/meal_info.csv` when meal names or categories are needed
- `data/raw/fulfilment_center_info.csv` when fulfillment-center information is needed

Required training columns are:

- `meal_id`
- `center_id`
- `emailer_for_promotion`
- `homepage_featured`
- `num_orders`
- `base_price`
- `checkout_price`
- `week`

Before analysis, verify that the input files exist and preserve a copy of raw row counts for auditing.

## Analytical Workflow

### 1. Read and Validate the Data

- Read raw data in Python without overwriting or modifying files inside `data/raw/`.
- Verify required columns and data types.
- Count rows and missing values before cleaning.
- Define rows with a valid numeric `num_orders`, `meal_id`, `center_id`, and valid promotion indicator.
- Document every cleaning decision in the notebook.

### 2. Create a Comparable Promotion Dataset

For each analysis:

- Analyze `emailer_for_promotion` and `homepage_featured` separately.
- Group observations by `meal_id` and `center_id`.
- Within each group, retain only centers and meals that have observations in both promotion states.
- Include a zero-promotion state and a one-promotion state only.
- Exclude meal-center groups that lack comparable observations on both sides.
- Prefer matched weekly observations when available so the two states can be compared over common or overlapping time periods.

Report the number of excluded meal-center groups and the reason for exclusion.

### 3. Calculate Promotion Effects

For each comparable `meal_id`-`center_id` group:

- Calculate average `num_orders` when promotion equals zero.
- Calculate average `num_orders` when promotion equals one.
- Calculate the absolute difference:

  `promoted average - unpromoted average`

- Calculate the percentage difference:

  `(promoted average - unpromoted average) / unpromoted average * 100`

When the unpromoted average is zero, do not calculate or report percentage difference. Report the absolute difference and explain that percentage change is undefined.

After the group-level calculations, aggregate results clearly. Summarize how many meal-center groups have positive, negative, and undefined percentage differences.

### 4. Perform a Statistical Comparison

When paired observations are available for the same meal, center, and week or another clearly documented matching unit:

- Inspect paired differences for symmetry and outliers.
- Check whether paired differences approximate a normal distribution.
- Use an appropriate paired test based on assumptions:
  - A paired t-test when paired differences are approximately normal and free from extreme influential outliers.
  - A Wilcoxon signed-rank test when paired differences are non-normal or paired observations contain meaningful outliers.

If pairing is not defensible, clearly state that only an unpaired or descriptive comparison was performed. Do not claim paired evidence where the observations are not matched.

Test the two-sided alternative at `alpha = 0.05` and report:

- Sample size
- P-value
- Effect size
- Statistical significance
- Confidence interval when practical

Use a paired mean difference or standardized mean difference appropriate to the selected test. Explain the choice of effect-size measure.

### 5. Test Email and Homepage Promotions Separately

Never combine `emailer_for_promotion` and `homepage_featured` into a single promotion indicator. Create separate outputs for:

- Email promotion status
- Homepage feature status

When both promotions occur, retain that condition in the data and consider it as a confounder. Do not assign an effect solely to email or homepage promotion when the other is also present.

### 6. Consider Discounts and Confounding Factors

Calculate discount as:

`(base_price - checkout_price) / base_price`

Compare discount distributions and median or average discounts across promoted and unpromoted states. Consider differences in:

- Discount magnitude
- Week and seasonality
- Meal type and category
- Fulfillment-center characteristics
- Repeated meal-center exposure
- Email and homepage promotion overlap

Use stratification or matching when enough comparable observations exist. If adjustment is not reliable, report descriptive discount and confounding evidence only.

### 7. Interpret the Result

- Report association, not causal impact.
- Explicitly describe whether the result is statistically significant at `alpha = 0.05`.
- Distinguish statistical significance from practical significance.
- Explain the effect direction and magnitude.
- Do not interpret correlation or promotional association as causation.
- Identify limitations caused by observational data, overlapping promotions, seasonality, missing observations, and potential unmeasured confounding.

## Validation Rules

- Print row counts before and after every merge or deletion.
- Verify that the total number of orders remains unchanged after merging.
- Never alter any file in `data/raw/`.
- Confirm that every statistical group contains the same `meal_id` and `center_id` on both sides.
- Exclude meal-center groups with no observations in both promotion states.
- Validate promotion flags as binary before analysis.
- Verify that the sample size is the number of paired or independent units used in the selected test.
- Report assumptions and test-selection reasoning.
- If assumptions or comparability cannot be established, stop short of hypothesis testing and present descriptive evidence with limitations.

## Expected Outputs

The notebook or result section should include:

- Data and cleaning summary
- Number of comparable meal-center groups
- Email promotion results
- Homepage promotion results
- Average promoted and unpromoted orders
- Absolute differences
- Percentage differences
- Sample size
- Selected statistical test
- P-value
- Effect size
- Significance result at `alpha = 0.05`
- Discount comparison
- Confounder and overlap discussion
- Limitations
- Evidence-based recommendations

Charts must use insight-driven titles and be saved as PNG files in `reports/figures/` when the user requests charts or reporting.

## Limitations

- Promotional assignment may be non-random.
- Email and homepage promotions may overlap.
- Discounts may cause or accompany promotional demand changes.
- Weekly, seasonal, inventory, and operational factors may affect orders.
- Small or highly variable samples can reduce reliability.
- Aggregate or unpaired comparisons may conceal differences at the meal-center level.
- A statistically significant result may not be practically important.
- Results establish association under the data and matching strategy, not causation.
