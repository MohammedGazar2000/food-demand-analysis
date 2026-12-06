# fda-2026
RANDOM_STATE = 4217

import json
import time
import numpy as np
import pandas as pd

from forecast_data import (
    load_data,
    temporal_split,
    FEATURES,
    TARGET
)

from forecast_baseline import (
    baseline_predict,
    evaluate,
    OUTPUT
)

from forecast_linear import build_linear_model

from forecast_random_forest import (
    build_random_forest_model,
    RF_PARAMS
)


if __name__ == "__main__":

    data, future = load_data()

    training, holdout = temporal_split(data)

    inner_train, validation = temporal_split(training)

    assert inner_train.week.max() < validation.week.min()
    assert validation.week.max() < holdout.week.min()

    print("=== TEMPORAL VALIDATION ===")

    for name, df in [
        ("Inner training", inner_train),
        ("Validation", validation),
        ("Reserved holdout", holdout)
    ]:
        print(name)
        print("Records:", len(df))
        print("Weeks:", df.week.nunique())
        print("Start:", df.week_start.min().date())
        print("End:", df.week_end.max().date())

    results = []

    baseline, counts = baseline_predict(
        inner_train,
        validation.drop(columns=[TARGET])
    )

    results.append({
        "model": "Baseline",
        "configuration": None,
        **evaluate(validation[TARGET], baseline)
    })

    print("\nTraining validation Linear Regression...",
          flush=True)

    linear = build_linear_model()

    linear.fit(
        inner_train[FEATURES],
        inner_train[TARGET]
    )

    pred = np.maximum(
        linear.predict(validation[FEATURES]), 0
    )

    results.append({
        "model": "Linear Regression",
        "configuration": None,
        **evaluate(validation[TARGET], pred)
    })

    configurations = {
        "RF_Original": dict(RF_PARAMS),
        "RF_Enhanced": {
            **RF_PARAMS,
            "max_depth": 20,
            "min_samples_leaf": 4
        }
    }

    for name, params in configurations.items():

        print("\nTraining", name, flush=True)

        start = time.perf_counter()

        model = build_random_forest_model(params)

        model.fit(
            inner_train[FEATURES],
            inner_train[TARGET]
        )

        pred = np.maximum(
            model.predict(validation[FEATURES]), 0
        )

        assert np.isfinite(pred).all()
        assert len(pred) == len(validation)

        metrics = evaluate(
            validation[TARGET], pred
        )

        results.append({
            "model": name,
            "configuration": params,
            **metrics
        })

        print("MAE:", metrics["MAE"])
        print("Training seconds:",
              round(time.perf_counter() - start, 2))

    best = min(results, key=lambda x: x["MAE"])

    comparison = pd.DataFrame(results)

    columns = [
        "model", "MAE", "RMSE",
        "WAPE_pct", "R2", "Mean_Bias"
    ]

    print("\n=== VALIDATION COMPARISON ===")

    print(
        comparison[columns]
        .sort_values("MAE")
        .to_string(index=False)
    )

    selection = {
        "selection_metric": "MAE",
        "training_weeks": int(
            inner_train.week.nunique()
        ),
        "validation_weeks": int(
            validation.week.nunique()
        ),
        "results": results,
        "selected_model": best
    }

    with open(
        OUTPUT / "validation_selection.json",
        "w", encoding="utf-8"
    ) as f:
        json.dump(selection, f, indent=2,
                  allow_nan=False)

    print("\n=== SELECTED MODEL ===")
    print("Model:", best["model"])
    print("MAE:", best["MAE"])
    print("Configuration:", best["configuration"])

    print("\nTemporal separation: PASS")
    print("Validation completed successfully")
