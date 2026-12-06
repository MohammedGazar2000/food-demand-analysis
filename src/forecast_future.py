# fda-2026
RANDOM_STATE = 4217

import json
import time
import numpy as np
import pandas as pd

from forecast_data import (
    load_data,
    RAW,
    FEATURES,
    TARGET
)

from forecast_baseline import OUTPUT
from forecast_random_forest import build_random_forest_model


if __name__ == "__main__":

    data, future = load_data()

    with open(
        OUTPUT / "final_evaluation.json",
        encoding="utf-8"
    ) as f:
        evaluation = json.load(f)

    params = evaluation["configuration"]

    assert evaluation["selected_model"] == "RF_Enhanced"
    assert params["random_state"] == RANDOM_STATE

    assert TARGET not in future.columns
    assert data.week.max() < future.week.min()
    assert len(data) == 456548
    assert len(future) == 32573

    print("=== FUTURE DEMAND FORECASTING ===")
    print("Model:", evaluation["selected_model"])
    print("Configuration:", params)
    print("Training records:", len(data))
    print("Future records:", len(future))

    print("\nTraining on all historical data...",
          flush=True)

    start = time.perf_counter()

    model = build_random_forest_model(params)

    model.fit(
        data[FEATURES],
        data[TARGET]
    )

    duration = time.perf_counter() - start

    print("Generating future predictions...",
          flush=True)

    predictions = np.maximum(
        model.predict(future[FEATURES]), 0
    )

    assert len(predictions) == len(future)
    assert np.isfinite(predictions).all()
    assert (predictions >= 0).all()

    results = future[
        [
            "id", "week", "week_start",
            "week_end", "meal_id", "center_id",
            "category", "cuisine", "center_type"
        ]
    ].copy()

    results["predicted_orders"] = predictions

    original = pd.read_csv(
        RAW / "test.csv",
        usecols=["id"]
    )

    assert original["id"].is_unique
    assert results["id"].is_unique

    results = original.merge(
        results,
        on="id",
        how="left",
        validate="one_to_one",
        sort=False
    )

    assert np.array_equal(
        results["id"].to_numpy(),
        original["id"].to_numpy()
    )

    assert results["predicted_orders"].notna().all()

    results.to_csv(
        OUTPUT / "future_predictions.csv",
        index=False
    )

    submission = results[
        ["id", "predicted_orders"]
    ].rename(
        columns={"predicted_orders": TARGET}
    )

    submission.to_csv(
        OUTPUT / "future_submission.csv",
        index=False
    )

    weekly = results.groupby(
        ["week", "week_start", "week_end"],
        as_index=False
    ).agg(
        predicted_orders=("predicted_orders", "sum"),
        records=("id", "size")
    ).sort_values("week")

    assert len(weekly) == 10

    assert np.isclose(
        weekly["predicted_orders"].sum(),
        results["predicted_orders"].sum()
    )

    weekly.to_csv(
        OUTPUT / "future_weekly_forecast.csv",
        index=False
    )

    categories = results.groupby(
        "category", as_index=False
    )["predicted_orders"].sum().sort_values(
        "predicted_orders", ascending=False
    )

    categories.to_csv(
        OUTPUT / "future_category_forecast.csv",
        index=False
    )

    peak = weekly.loc[
        weekly["predicted_orders"].idxmax()
    ]

    lowest = weekly.loc[
        weekly["predicted_orders"].idxmin()
    ]

    summary = {
        "model": evaluation["selected_model"],
        "configuration": params,
        "training_records": len(data),
        "future_records": len(results),
        "future_weeks": len(weekly),
        "forecast_start": str(
            results.week_start.min().date()
        ),
        "forecast_end": str(
            results.week_end.max().date()
        ),
        "total_predicted_orders": float(
            predictions.sum()
        ),
        "mean_weekly_orders": float(
            weekly.predicted_orders.mean()
        ),
        "peak_start": str(peak.week_start.date()),
        "peak_end": str(peak.week_end.date()),
        "peak_predicted_orders": float(
            peak.predicted_orders
        ),
        "lowest_start": str(
            lowest.week_start.date()
        ),
        "lowest_end": str(lowest.week_end.date()),
        "lowest_predicted_orders": float(
            lowest.predicted_orders
        ),
        "training_seconds": duration
    }

    with open(
        OUTPUT / "future_forecast_summary.json",
        "w", encoding="utf-8"
    ) as f:
        json.dump(
            summary, f, indent=2,
            allow_nan=False
        )

    print("\n=== WEEKLY DEMAND FORECAST ===")

    display_weekly = weekly[
        ["week_start", "week_end",
         "predicted_orders", "records"]
    ].copy()

    display_weekly["predicted_orders"] = (
        display_weekly["predicted_orders"]
        .round().astype(int)
    )

    print(display_weekly.to_string(index=False))

    print("\n=== TOP 5 FORECAST CATEGORIES ===")
    print(categories.head(5).to_string(index=False))

    print("\n=== FORECAST SUMMARY ===")

    print(f"Total predicted orders: {predictions.sum():,.0f}")

    print(
        f"Average weekly demand: "
        f"{weekly.predicted_orders.mean():,.0f}"
    )

    print(
        "Peak period:",
        peak.week_start.date(),
        "to",
        peak.week_end.date()
    )

    print(
        "Lowest period:",
        lowest.week_start.date(),
        "to",
        lowest.week_end.date()
    )

    print(f"Training seconds: {duration:.2f}")

    print("\nFuture record coverage: PASS")
    print("Original ID order: PASS")
    print("Non-negative predictions: PASS")
    print("Missing predictions: 0")
    print("Weekly reconciliation: PASS")
    print("Future accuracy: NOT AVAILABLE")
    print("Future forecasting completed successfully")
