# fda-2026
RANDOM_STATE = 4217

import json
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from forecast_data import (
    load_data,
    temporal_split,
    TARGET
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "processed" / "ml"


def baseline_predict(training, forecast_rows):

    assert TARGET not in forecast_rows.columns
    assert training.week.max() < forecast_rows.week.min()

    history = (
        training.sort_values("week")
        .drop_duplicates(
            ["meal_id", "center_id"],
            keep="last"
        )
    )

    last_seen = {
        (r.meal_id, r.center_id):
        (r.week, float(r.num_orders))
        for r in history.itertuples(index=False)
    }

    meal_means = training.groupby(
        "meal_id"
    )[TARGET].mean().to_dict()

    global_mean = float(training[TARGET].mean())

    predictions = pd.Series(
        index=forecast_rows.index, dtype=float
    )

    counts = {
        "previous_week": 0,
        "last_available": 0,
        "meal_mean": 0,
        "global_mean": 0
    }

    for week, rows in forecast_rows.groupby(
        "week", sort=True
    ):
        updates = {}

        for r in rows.itertuples():
            key = (r.meal_id, r.center_id)

            if key in last_seen:
                previous_week, value = last_seen[key]

                if previous_week == week - 1:
                    counts["previous_week"] += 1
                else:
                    counts["last_available"] += 1

            elif r.meal_id in meal_means:
                value = meal_means[r.meal_id]
                counts["meal_mean"] += 1

            else:
                value = global_mean
                counts["global_mean"] += 1

            value = max(0.0, float(value))

            predictions.loc[r.Index] = value
            updates[key] = (week, value)

        # Use predictions, not actual holdout demand.
        last_seen.update(updates)

    assert predictions.notna().all()
    assert np.isfinite(predictions).all()
    assert predictions.ge(0).all()

    return predictions, counts


def evaluate(actual, predicted):
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    assert len(actual) == len(predicted)
    assert actual.sum() > 0

    return {
        "MAE": float(mean_absolute_error(actual, predicted)),
        "RMSE": float(np.sqrt(
            mean_squared_error(actual, predicted)
        )),
        "WAPE_pct": float(
            np.abs(actual - predicted).sum()
            / actual.sum() * 100
        ),
        "R2": float(r2_score(actual, predicted)),
        "Mean_Bias": float(
            np.mean(predicted - actual)
        )
    }


if __name__ == "__main__":

    data, future = load_data()
    training, testing = temporal_split(data)

    predictions, counts = baseline_predict(
        training,
        testing.drop(columns=[TARGET])
    )

    metrics = evaluate(
        testing[TARGET],
        predictions
    )

    OUTPUT.mkdir(parents=True, exist_ok=True)

    results = testing[
        ["id", "week", "week_start", "week_end",
         "meal_id", "center_id", TARGET]
    ].copy()

    results["predicted_orders"] = predictions

    results.to_csv(
        OUTPUT / "baseline_predictions.csv",
        index=False
    )

    with open(
        OUTPUT / "baseline_metrics.json",
        "w", encoding="utf-8"
    ) as f:
        json.dump(metrics, f, indent=2)

    print("=== BASELINE RESULTS ===")
    print("Training records:", len(training))
    print("Testing records:", len(testing))

    for key, value in metrics.items():
        print(f"{key}: {value:.6f}")

    print("\n=== PREDICTION SOURCES ===")

    for key, value in counts.items():
        print(f"{key}: {value:,}")

    print("\nData leakage prevention: PASS")
    print("Prediction validation: PASS")
    print("Baseline completed successfully")
