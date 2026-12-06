# fda-2026
RANDOM_STATE = 4217

import json
import time
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OrdinalEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor

from forecast_data import (
    load_data,
    temporal_split,
    FEATURES,
    NUMERIC_FEATURES,
    CATEGORICAL_FEATURES,
    TARGET
)

from forecast_baseline import evaluate, OUTPUT


RF_PARAMS = {
    "n_estimators": 40,
    "max_depth": 16,
    "min_samples_leaf": 6,
    "max_features": 0.8,
    "random_state": RANDOM_STATE,
    "n_jobs": 2
}


def build_random_forest_model(params=None):

    preprocessing = ColumnTransformer([
        (
            "numeric",
            "passthrough",
            NUMERIC_FEATURES
        ),
        (
            "categorical",
            OrdinalEncoder(
                handle_unknown="use_encoded_value",
                unknown_value=-1
            ),
            CATEGORICAL_FEATURES
        )
    ])

    return Pipeline([
        ("preprocessing", preprocessing),
        ("model", RandomForestRegressor(
            **(RF_PARAMS if params is None else params)
        ))
    ])


if __name__ == "__main__":

    data, future = load_data()
    training, testing = temporal_split(data)

    X_train = training[FEATURES]
    y_train = training[TARGET]

    X_test = testing[FEATURES]
    y_test = testing[TARGET]

    assert TARGET not in X_train.columns
    assert TARGET not in X_test.columns

    for name in ["baseline", "linear"]:
        saved = pd.read_csv(
            OUTPUT / f"{name}_predictions.csv"
        )

        assert np.array_equal(
            saved["id"].to_numpy(),
            testing["id"].to_numpy()
        )

    print("Training Random Forest...", flush=True)
    print("Configuration:", RF_PARAMS, flush=True)

    start = time.perf_counter()

    model = build_random_forest_model()
    model.fit(X_train, y_train)

    duration = time.perf_counter() - start

    predictions = np.maximum(
        model.predict(X_test), 0
    )

    assert len(predictions) == len(testing)
    assert np.isfinite(predictions).all()
    assert (predictions >= 0).all()

    metrics = evaluate(y_test, predictions)

    with open(
        OUTPUT / "baseline_metrics.json",
        encoding="utf-8"
    ) as f:
        baseline_metrics = json.load(f)

    with open(
        OUTPUT / "linear_metrics.json",
        encoding="utf-8"
    ) as f:
        linear_metrics = json.load(f)

    improvement = (
        (baseline_metrics["MAE"] - metrics["MAE"])
        / baseline_metrics["MAE"] * 100
    )

    metrics["MAE_improvement_pct"] = improvement

    results = testing[
        ["id", "week", "week_start", "week_end",
         "meal_id", "center_id", TARGET]
    ].copy()

    results["predicted_orders"] = predictions

    results.to_csv(
        OUTPUT / "random_forest_predictions.csv",
        index=False
    )

    with open(
        OUTPUT / "random_forest_metrics.json",
        "w", encoding="utf-8"
    ) as f:
        json.dump(metrics, f, indent=2)

    with open(
        OUTPUT / "random_forest_config.json",
        "w", encoding="utf-8"
    ) as f:
        json.dump(RF_PARAMS, f, indent=2)

    importances = pd.DataFrame({
        "feature": FEATURES,
        "importance": model.named_steps[
            "model"
        ].feature_importances_
    }).sort_values("importance", ascending=False)

    importances.to_csv(
        OUTPUT / "random_forest_importance.csv",
        index=False
    )

    print("\n=== RANDOM FOREST RESULTS ===")
    print("Training records:", len(training))
    print("Testing records:", len(testing))
    print(f"Training seconds: {duration:.2f}")

    for key, value in metrics.items():
        print(f"{key}: {value:.6f}")

    print("\n=== MODEL COMPARISON ===")

    comparison = pd.DataFrame([
        {"Model": "Baseline", **baseline_metrics},
        {"Model": "Linear Regression", **linear_metrics},
        {"Model": "Random Forest", **metrics}
    ]).sort_values("MAE")

    print(comparison.to_string(index=False))

    print("\n=== FEATURE IMPORTANCE ===")
    print(importances.to_string(index=False))

    print("\nBest model by MAE:",
          comparison.iloc[0]["Model"])

    print("Same evaluation records: PASS")
    print("Prediction validation: PASS")
    print("Random Forest completed successfully")
