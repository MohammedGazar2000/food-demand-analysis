# fda-2026
RANDOM_STATE = 4217

import json
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression

from forecast_data import (
    load_data,
    temporal_split,
    FEATURES,
    NUMERIC_FEATURES,
    CATEGORICAL_FEATURES,
    TARGET
)

from forecast_baseline import evaluate, OUTPUT


def build_linear_model():

    preprocessing = ColumnTransformer(
        transformers=[
            (
                "numeric",
                StandardScaler(),
                NUMERIC_FEATURES
            ),
            (
                "categorical",
                OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=True
                ),
                CATEGORICAL_FEATURES
            )
        ],
        sparse_threshold=1.0
    )

    return Pipeline([
        ("preprocessing", preprocessing),
        ("model", LinearRegression())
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

    baseline = pd.read_csv(
        OUTPUT / "baseline_predictions.csv"
    )

    assert np.array_equal(
        baseline["id"].to_numpy(),
        testing["id"].to_numpy()
    )

    print("Training Linear Regression...", flush=True)

    model = build_linear_model()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    predictions = np.maximum(predictions, 0)

    assert len(predictions) == len(testing)
    assert np.isfinite(predictions).all()
    assert (predictions >= 0).all()

    metrics = evaluate(y_test, predictions)

    with open(
        OUTPUT / "baseline_metrics.json",
        encoding="utf-8"
    ) as f:
        baseline_metrics = json.load(f)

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
        OUTPUT / "linear_predictions.csv",
        index=False
    )

    with open(
        OUTPUT / "linear_metrics.json",
        "w", encoding="utf-8"
    ) as f:
        json.dump(metrics, f, indent=2)

    print("\n=== LINEAR REGRESSION RESULTS ===")
    print("Training records:", len(training))
    print("Testing records:", len(testing))

    for key, value in metrics.items():
        print(f"{key}: {value:.6f}")

    print("\n=== COMPARISON ===")
    print("Baseline MAE:", baseline_metrics["MAE"])
    print("Linear MAE:", metrics["MAE"])
    print(f"Improvement: {improvement:.2f}%")

    print("\nSame evaluation records: PASS")
    print("Prediction validation: PASS")
    print("Linear Regression completed successfully")
