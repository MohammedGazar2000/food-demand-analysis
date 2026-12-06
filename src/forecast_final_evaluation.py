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

from forecast_baseline import evaluate, OUTPUT
from forecast_random_forest import build_random_forest_model


if __name__ == "__main__":

    data, future = load_data()
    training, testing = temporal_split(data)

    with open(
        OUTPUT / "validation_selection.json",
        encoding="utf-8"
    ) as f:
        selection = json.load(f)

    selected = selection["selected_model"]
    params = selected["configuration"]

    assert selected["model"] == "RF_Enhanced"
    assert params["random_state"] == RANDOM_STATE
    assert training.week.max() < testing.week.min()

    print("=== FINAL MODEL EVALUATION ===")
    print("Selected model:", selected["model"])
    print("Configuration:", params)
    print("Training records:", len(training))
    print("Testing records:", len(testing))

    previous_models = {
        "Baseline": "baseline",
        "Linear Regression": "linear",
        "RF Original": "random_forest"
    }

    comparison = []

    for name, filename in previous_models.items():

        saved = pd.read_csv(
            OUTPUT / f"{filename}_predictions.csv"
        )

        assert np.array_equal(
            saved["id"].to_numpy(),
            testing["id"].to_numpy()
        )

        assert np.array_equal(
            saved[TARGET].to_numpy(),
            testing[TARGET].to_numpy()
        )

        metrics = evaluate(
            testing[TARGET],
            saved["predicted_orders"]
        )

        comparison.append({
            "Model": name,
            **metrics
        })

    print("\nTraining selected model...", flush=True)

    model = build_random_forest_model(params)

    start = time.perf_counter()

    model.fit(
        training[FEATURES],
        training[TARGET]
    )

    duration = time.perf_counter() - start

    predictions = np.maximum(
        model.predict(testing[FEATURES]), 0
    )

    assert len(predictions) == len(testing)
    assert np.isfinite(predictions).all()
    assert (predictions >= 0).all()

    metrics = evaluate(
        testing[TARGET], predictions
    )

    comparison.append({
        "Model": "RF Enhanced",
        **metrics
    })

    baseline_mae = comparison[0]["MAE"]

    table = pd.DataFrame(comparison)

    table["MAE_improvement_pct"] = (
        (baseline_mae - table["MAE"])
        / baseline_mae * 100
    )

    table = table.sort_values("MAE")

    results = testing[
        ["id", "week", "week_start", "week_end",
         "meal_id", "center_id", TARGET]
    ].copy()

    results["predicted_orders"] = predictions

    results.to_csv(
        OUTPUT / "selected_predictions.csv",
        index=False
    )

    table.to_csv(
        OUTPUT / "final_model_comparison.csv",
        index=False
    )

    importances = pd.DataFrame({
        "feature": FEATURES,
        "importance": model.named_steps[
            "model"
        ].feature_importances_
    }).sort_values(
        "importance", ascending=False
    )

    importances.to_csv(
        OUTPUT / "selected_feature_importance.csv",
        index=False
    )

    final_results = {
        "selected_model": selected["model"],
        "configuration": params,
        "selection_validation_MAE": selected["MAE"],
        "training_records": len(training),
        "testing_records": len(testing),
        "training_seconds": duration,
        "holdout_metrics": metrics,
        "MAE_improvement_pct": (
            (baseline_mae - metrics["MAE"])
            / baseline_mae * 100
        )
    }

    with open(
        OUTPUT / "final_evaluation.json",
        "w", encoding="utf-8"
    ) as f:
        json.dump(
            final_results, f,
            indent=2, allow_nan=False
        )

    print("\n=== FINAL COMPARISON ===")
    print(table.to_string(index=False))

    print("\n=== SELECTED FEATURE IMPORTANCE ===")
    print(importances.to_string(index=False))

    print("\n=== FINAL SELECTED MODEL ===")
    print("Model:", selected["model"])
    print(f"Training seconds: {duration:.2f}")

    for key, value in metrics.items():
        print(f"{key}: {value:.6f}")

    print(
        "Improvement vs baseline:",
        round(final_results["MAE_improvement_pct"], 4),
        "%"
    )

    print("\nSame evaluation records: PASS")
    print("Prediction validation: PASS")
    print("Validation-based selection: PASS")
    print("Final evaluation completed successfully")
