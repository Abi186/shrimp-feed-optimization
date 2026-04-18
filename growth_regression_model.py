import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


DATA_FILE = "synthetic_shrimp_farm_analytics_1000.csv"
TARGET_COL = "Growth_Rate_percent"
FEATURE_COLS = [
    "Feed_Provided_grams",
    "Water_Temperature_C",
    "Salinity_ppt",
    "Survival_Rate_percent",
]


def main() -> None:
    # Load dataset
    df = pd.read_csv(DATA_FILE)

    # Select features and target
    x = df[FEATURE_COLS]
    y = df[TARGET_COL]

    # 1) Train-test split (80/20)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42
    )

    # 2) Train Linear Regression model
    model = LinearRegression()
    model.fit(x_train, y_train)

    # 3) Predict growth
    y_pred = model.predict(x_test)

    # 4) Evaluate using R2 and MAE
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)

    print("=== Growth Rate Regression (LinearRegression) ===")
    print(f"Dataset rows: {len(df)}")
    print(f"Training rows: {len(x_train)}")
    print(f"Testing rows: {len(x_test)}")
    print(f"\nTarget: {TARGET_COL}")
    print("Features:")
    for col in FEATURE_COLS:
        print(f"- {col}")

    print("\nModel coefficients:")
    for col, coef in zip(FEATURE_COLS, model.coef_):
        print(f"- {col}: {coef:.6f}")
    print(f"- Intercept: {model.intercept_:.6f}")

    print("\nEvaluation metrics:")
    print(f"- R2 Score: {r2:.4f}")
    print(f"- MAE: {mae:.4f}")

    print("\nSample predictions (first 5 test rows):")
    preview = pd.DataFrame(
        {
            "Actual_Growth_Rate_percent": y_test.values[:5],
            "Predicted_Growth_Rate_percent": y_pred[:5],
        }
    )
    print(preview.to_string(index=False))


if __name__ == "__main__":
    main()
