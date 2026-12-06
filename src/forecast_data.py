# fda-2026
RANDOM_STATE = 4217

from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

TARGET = "num_orders"

NUMERIC_FEATURES = [
    "week", "checkout_price", "base_price",
    "discount_pct", "op_area",
    "emailer_for_promotion", "homepage_featured"
]

CATEGORICAL_FEATURES = [
    "meal_id", "center_id", "category",
    "cuisine", "center_type",
    "city_code", "region_code"
]

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES


def load_data():
    train = pd.read_csv(RAW / "train.csv")
    future = pd.read_csv(RAW / "test.csv")
    meals = pd.read_csv(RAW / "meal_info.csv")
    centers = pd.read_csv(
        RAW / "fulfilment_center_info.csv"
    )

    assert TARGET in train.columns
    assert TARGET not in future.columns

    def prepare(df):
        original_rows = len(df)

        df = df.merge(
            meals, on="meal_id",
            how="left", validate="many_to_one"
        )

        df = df.merge(
            centers, on="center_id",
            how="left", validate="many_to_one"
        )

        assert len(df) == original_rows
        assert df["base_price"].gt(0).all()
        assert df["id"].is_unique

        assert not df.duplicated(
            ["week", "meal_id", "center_id"]
        ).any()

        df["discount_pct"] = (
            (df["base_price"] - df["checkout_price"])
            / df["base_price"] * 100
        )

        for col in ["week_start", "week_end"]:
            df[col] = pd.to_datetime(
                df[col], format="mixed"
            ).dt.normalize()

        for col in CATEGORICAL_FEATURES:
            assert df[col].notna().all()
            df[col] = df[col].astype(str)

        assert not df[FEATURES].isna().any().any()

        assert np.isfinite(
            df[NUMERIC_FEATURES].to_numpy()
        ).all()

        return df

    train = prepare(train)
    future = prepare(future)

    assert train[TARGET].ge(0).all()

    dates = pd.concat([
        train[["week", "week_start", "week_end"]],
        future[["week", "week_start", "week_end"]]
    ]).drop_duplicates().sort_values("week")

    assert dates["week"].is_unique
    assert dates["week"].diff().dropna().eq(1).all()

    assert dates["week_start"].diff().dropna().eq(
        pd.Timedelta(days=7)
    ).all()

    assert (
        dates["week_end"] - dates["week_start"]
    ).eq(pd.Timedelta(days=6)).all()

    assert train["week"].max() < future["week"].min()

    return train, future


def temporal_split(data):
    weeks = sorted(data["week"].unique())
    holdout_weeks = weeks[-10:]

    training = data[
        data["week"] < holdout_weeks[0]
    ].copy()

    testing = data[
        data["week"].isin(holdout_weeks)
    ].copy()

    assert training["week"].max() < testing["week"].min()
    assert len(training) + len(testing) == len(data)

    return training, testing


if __name__ == "__main__":
    data, future = load_data()
    training, testing = temporal_split(data)

    print("=== FEATURE ENGINEERING ===")
    print("Features:", len(FEATURES))
    print("Numerical features:", len(NUMERIC_FEATURES))
    print("Categorical features:", len(CATEGORICAL_FEATURES))

    print("\n=== TEMPORAL SPLIT ===")

    for name, df in [
        ("Training", training),
        ("Testing", testing),
        ("Future", future)
    ]:
        print("\n", name)
        print("Records:", len(df))
        print("Weeks:", df["week"].nunique())
        print("Start:", df["week_start"].min().date())
        print("End:", df["week_end"].max().date())

    print("\nDate mapping: PASS")
    print("Temporal separation: PASS")
    print("Missing features: 0")
    print("Data preparation: PASS")
