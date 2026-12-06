# fda-2026
RANDOM_STATE = 4217

import json
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from matplotlib.ticker import StrMethodFormatter
from pathlib import Path
from PIL import Image

from forecast_baseline import OUTPUT

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "reports" / "figures"

FIGURES.mkdir(parents=True, exist_ok=True)

NAVY = "#142D4E"
TEAL = "#0D9488"
AMBER = "#F59E0B"
GRAY = "#94A3B8"
RED = "#DC2626"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 17,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white"
})

generated = []


def save(fig, name):
    path = FIGURES / name
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    generated.append(path)
    print("Created:", name)


def setup(title, ylabel):
    fig, ax = plt.subplots(
        figsize=(12, 6.5),
        layout="constrained"
    )
    ax.set_title(title, loc="left", color=NAVY, pad=18)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(
        StrMethodFormatter("{x:,.0f}")
    )
    return fig, ax


def date_labels(df):
    start = pd.to_datetime(df["week_start"])
    end = pd.to_datetime(df["week_end"])
    return (
        start.dt.strftime("%d %b")
        + " - "
        + end.dt.strftime("%d %b")
    )


comparison = pd.read_csv(
    OUTPUT / "final_model_comparison.csv"
).sort_values("MAE")

with open(
    OUTPUT / "validation_selection.json",
    encoding="utf-8"
) as f:
    selection = json.load(f)

validation = pd.DataFrame(
    selection["results"]
).sort_values("MAE")

selected = pd.read_csv(
    OUTPUT / "selected_predictions.csv"
)

baseline = pd.read_csv(
    OUTPUT / "baseline_predictions.csv"
)

importance = pd.read_csv(
    OUTPUT / "selected_feature_importance.csv"
)

future = pd.read_csv(
    OUTPUT / "future_predictions.csv"
)

weekly_future = pd.read_csv(
    OUTPUT / "future_weekly_forecast.csv"
).sort_values("week")

assert len(selected) == 32821
assert len(future) == 32573
assert len(weekly_future) == 10

assert np.array_equal(
    selected["id"], baseline["id"]
)

assert np.array_equal(
    selected["num_orders"], baseline["num_orders"]
)

assert np.isclose(
    future.predicted_orders.sum(),
    weekly_future.predicted_orders.sum()
)

# 09 - Final model comparison

fig, ax = setup(
    "Demand Forecasting - Model Comparison",
    "Mean Absolute Error (orders)"
)

bars = ax.bar(
    comparison["Model"],
    comparison["MAE"],
    color=[
        TEAL if m == "RF Enhanced" else GRAY
        for m in comparison["Model"]
    ]
)

ax.bar_label(bars, fmt="%.2f", padding=5)
ax.set_ylim(0, comparison.MAE.max() * 1.18)

save(fig, "09_ml_model_mae_comparison.png")


# 10 - Temporal validation

fig, ax = setup(
    "Temporal Validation - Model Selection",
    "Validation MAE (orders)"
)

bars = ax.bar(
    validation["model"],
    validation["MAE"],
    color=[
        TEAL if m == "RF_Enhanced" else GRAY
        for m in validation["model"]
    ]
)

ax.bar_label(bars, fmt="%.2f", padding=5)
ax.set_ylim(0, validation.MAE.max() * 1.18)

save(fig, "10_ml_validation_comparison.png")


# Prepare holdout comparisons

holdout = selected.copy()

holdout["baseline_orders"] = (
    baseline["predicted_orders"].to_numpy()
)

holdout["selected_error"] = (
    holdout.num_orders
    - holdout.predicted_orders
).abs()

holdout["baseline_error"] = (
    holdout.num_orders
    - holdout.baseline_orders
).abs()

weekly_holdout = holdout.groupby(
    ["week_start", "week_end"],
    as_index=False
).agg(
    actual=("num_orders", "sum"),
    selected=("predicted_orders", "sum"),
    baseline=("baseline_orders", "sum"),
    selected_mae=("selected_error", "mean"),
    baseline_mae=("baseline_error", "mean")
).sort_values("week_start")

labels = date_labels(weekly_holdout)


# 11 - Actual vs predicted

fig, ax = setup(
    "Holdout Demand - Actual vs Predicted",
    "Weekly orders"
)

ax.plot(
    labels, weekly_holdout.actual,
    color=NAVY, marker="o",
    linewidth=2.5, label="Actual"
)

ax.plot(
    labels, weekly_holdout.selected,
    color=TEAL, marker="s",
    linewidth=2.5, label="RF Enhanced"
)

ax.plot(
    labels, weekly_holdout.baseline,
    color=GRAY, linestyle="--",
    label="Baseline"
)

ax.tick_params(axis="x", rotation=35)
ax.legend(frameon=False)

save(fig, "11_ml_actual_vs_predicted.png")


# 12 - Weekly forecasting error

fig, ax = setup(
    "Holdout Weekly Forecast Error",
    "MAE per record (orders)"
)

ax.plot(
    labels, weekly_holdout.baseline_mae,
    color=GRAY, marker="o",
    label="Baseline"
)

ax.plot(
    labels, weekly_holdout.selected_mae,
    color=TEAL, marker="s",
    linewidth=2.5, label="RF Enhanced"
)

ax.tick_params(axis="x", rotation=35)
ax.legend(frameon=False)

save(fig, "12_ml_weekly_error.png")


# 13 - Feature importance

imp = importance.sort_values("importance")

fig, ax = plt.subplots(
    figsize=(12, 8),
    layout="constrained"
)

bars = ax.barh(
    imp["feature"],
    imp["importance"] * 100,
    color=[
        TEAL if v >= imp.importance.nlargest(3).min()
        else GRAY
        for v in imp.importance
    ]
)

ax.set_title(
    "Random Forest Enhanced - Feature Importance",
    loc="left", color=NAVY, pad=18
)

ax.set_xlabel("Relative importance (%)")
ax.bar_label(bars, fmt="%.2f%%", padding=4)
ax.set_xlim(0, imp.importance.max() * 120)

save(fig, "13_ml_feature_importance.png")


# 14 - Future weekly forecast

fig, ax = setup(
    "Future Weekly Demand Forecast",
    "Predicted orders"
)

labels = date_labels(weekly_future)

ax.plot(
    labels,
    weekly_future.predicted_orders,
    color=TEAL, marker="o",
    linewidth=2.5
)

ax.fill_between(
    np.arange(len(weekly_future)),
    weekly_future.predicted_orders,
    color=TEAL, alpha=0.08
)

for i, value in enumerate(
    weekly_future.predicted_orders
):
    ax.annotate(
        f"{value:,.0f}",
        (i, value),
        xytext=(0, 9),
        textcoords="offset points",
        ha="center", fontsize=9
    )

ax.set_ylim(
    0, weekly_future.predicted_orders.max() * 1.15
)

ax.tick_params(axis="x", rotation=35)

save(fig, "14_ml_future_weekly_forecast.png")


# 15 - Future demand by category

categories = future.groupby(
    "category"
).predicted_orders.sum().sort_values()

fig, ax = plt.subplots(
    figsize=(12, 8),
    layout="constrained"
)

bars = ax.barh(
    categories.index,
    categories.values,
    color=TEAL
)

ax.set_title(
    "Future Demand by Meal Category",
    loc="left", color=NAVY, pad=18
)

ax.set_xlabel("Predicted orders")

ax.xaxis.set_major_formatter(
    StrMethodFormatter("{x:,.0f}")
)

ax.bar_label(
    bars,
    labels=[f"{v:,.0f}" for v in categories],
    padding=4
)

ax.set_xlim(0, categories.max() * 1.25)

save(fig, "15_ml_future_category_forecast.png")


# 16 - Future demand by center type

centers = future.groupby(
    "center_type"
).predicted_orders.sum().sort_values(
    ascending=False
)

fig, ax = setup(
    "Future Demand by Fulfilment Center Type",
    "Predicted orders"
)

bars = ax.bar(
    centers.index,
    centers.values,
    color=[NAVY, TEAL, GRAY][:len(centers)]
)

ax.bar_label(
    bars,
    labels=[f"{v:,.0f}" for v in centers],
    padding=5
)

ax.set_ylim(0, centers.max() * 1.18)

save(fig, "16_ml_future_center_type_forecast.png")


# Technical validation

print("\n=== FIGURE VALIDATION ===")

assert len(generated) == 8

for path in generated:

    with Image.open(path) as im:

        assert im.format == "PNG"

        width, height = im.size
        dpi = im.info.get("dpi", (0, 0))

        assert width >= 2000
        assert height >= 1200
        assert all(abs(x - 300) < 1 for x in dpi)

        im.verify()

    print(
        "PASS:", path.name,
        f"| {width}x{height} | 300 DPI"
    )

print("\n=== FORECAST BY CENTER TYPE ===")
print(centers.to_string())

print("\nNew figures:", len(generated))
print("Total project figures:",
      len(list(FIGURES.glob("*.png"))))

print("ML visualization completed successfully")
