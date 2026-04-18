from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd


DATA_FILE = "synthetic_shrimp_farm_analytics_1000.csv"
MODEL_CANDIDATES = [
    "growth_rate_linear_regression.pkl",
    "growth_regression_model.pkl",
    "growth_model.pkl",
]
DEFAULT_SALINITY_PPT = 18.0
MODEL_FEATURES = [
    "Feed_Provided_grams",
    "Water_Temperature_C",
    "Salinity_ppt",
    "Survival_Rate_percent",
]
MODEL_TARGET = "Growth_Rate_percent"


def recommend_feed(
    shrimp_average_weight_grams: float,
    water_temperature_c: float,
    survival_rate_percent: float,
) -> tuple[float, str]:
    """
    Rule-based feed recommendation.
    """
    base_feed = 0.18 * shrimp_average_weight_grams * 100
    recommended_feed = base_feed
    adjustments: list[str] = []

    if shrimp_average_weight_grams < 5:
        recommended_feed *= 1.20
        adjustments.append("Weight < 5g: feed increased by 20%")

    if shrimp_average_weight_grams > 15:
        recommended_feed *= 0.90
        adjustments.append("Weight > 15g: feed reduced by 10%")

    if water_temperature_c > 32:
        recommended_feed *= 0.85
        adjustments.append("Temperature > 32C: feed reduced by 15%")

    if survival_rate_percent < 80:
        recommended_feed *= 0.90
        adjustments.append("Survival rate < 80%: feed reduced by 10%")

    recommended_feed = round(recommended_feed, 2)

    if adjustments:
        explanation = (
            f"Base feed: {base_feed:.2f} g. "
            + "; ".join(adjustments)
            + f". Final recommended feed: {recommended_feed:.2f} g."
        )
    else:
        explanation = (
            f"Base feed: {base_feed:.2f} g. "
            f"No adjustment rules were triggered. "
            f"Final recommended feed: {recommended_feed:.2f} g."
        )

    return recommended_feed, explanation


def load_model() -> tuple[Optional[object], Optional[Path]]:
    """
    Load a trained sklearn model if a known model file exists.
    """
    try:
        import joblib
    except Exception:
        return None, None

    for candidate in MODEL_CANDIDATES:
        path = Path(candidate)
        if path.exists():
            try:
                model = joblib.load(path)
                return model, path
            except Exception:
                continue
    return None, None


def train_fallback_model_from_dataset() -> Optional[object]:
    """
    Train a quick fallback Linear Regression model from local dataset if present.
    """
    try:
        from sklearn.linear_model import LinearRegression
    except Exception:
        return None

    data_path = Path(DATA_FILE)
    if not data_path.exists():
        return None

    try:
        df = pd.read_csv(data_path)
        required_cols = MODEL_FEATURES + [MODEL_TARGET]
        if any(col not in df.columns for col in required_cols):
            return None
        x = df[MODEL_FEATURES]
        y = df[MODEL_TARGET]
        model = LinearRegression()
        model.fit(x, y)
        return model
    except Exception:
        return None


def predict_growth_rate(
    model: object,
    recommended_feed_grams: float,
    water_temperature_c: float,
    survival_rate_percent: float,
    salinity_ppt: float = DEFAULT_SALINITY_PPT,
) -> Optional[float]:
    """
    Predict growth rate using model if possible.
    """
    try:
        # Match previously used training feature set.
        input_df = pd.DataFrame(
            [
                {
                    MODEL_FEATURES[0]: recommended_feed_grams,
                    MODEL_FEATURES[1]: water_temperature_c,
                    MODEL_FEATURES[2]: salinity_ppt,
                    MODEL_FEATURES[3]: survival_rate_percent,
                }
            ]
        )

        if hasattr(model, "feature_names_in_"):
            expected = list(model.feature_names_in_)
            input_df = input_df.reindex(columns=expected)

        pred = model.predict(input_df)[0]
        return float(pred)
    except Exception:
        return None


def read_float(prompt: str) -> Optional[float]:
    raw = input(prompt).strip()
    if raw.lower() in {"exit", "quit", "q"}:
        return None
    try:
        return float(raw)
    except ValueError:
        print("Please enter a valid number or type 'exit' to quit.")
        return read_float(prompt)


def main() -> None:
    model, model_path = load_model()

    print("Shrimp Feed Optimization Live Prediction System")
    print("Type 'exit' at any prompt to stop.\n")

    if model is not None and model_path is not None:
        print(f"Loaded trained model: {model_path}")
    else:
        print("No trained model file found.")
        fallback_model = train_fallback_model_from_dataset()
        if fallback_model is not None:
            model = fallback_model
            print(
                f"Fallback model trained from {DATA_FILE} for live prediction."
            )
        else:
            print("Growth prediction will show as N/A.")
            print(
                "Tip: save a trained sklearn model as one of: "
                + ", ".join(MODEL_CANDIDATES)
            )

    while True:
        print("\nEnter shrimp pond inputs:")
        weight = read_float("Shrimp_Average_Weight_grams: ")
        if weight is None:
            print("Exiting live prediction system.")
            break

        temperature = read_float("Water_Temperature_C: ")
        if temperature is None:
            print("Exiting live prediction system.")
            break

        survival = read_float("Survival_Rate_percent: ")
        if survival is None:
            print("Exiting live prediction system.")
            break

        recommended_feed, explanation = recommend_feed(weight, temperature, survival)

        predicted_growth = None
        if model is not None:
            predicted_growth = predict_growth_rate(
                model=model,
                recommended_feed_grams=recommended_feed,
                water_temperature_c=temperature,
                survival_rate_percent=survival,
                salinity_ppt=DEFAULT_SALINITY_PPT,
            )

        print("\n--- Prediction Output ---")
        print(f"Recommended Feed_grams: {recommended_feed:.2f}")
        if predicted_growth is not None:
            print(f"Predicted Growth_Rate_percent: {predicted_growth:.3f}")
            print(
                f"(Prediction assumes Salinity_ppt = {DEFAULT_SALINITY_PPT:.1f} "
                "if not provided.)"
            )
        else:
            print("Predicted Growth_Rate_percent: N/A (trained model not available)")
        print(f"Explanation: {explanation}")


if __name__ == "__main__":
    main()
