import pandas as pd
from sklearn.linear_model import LinearRegression

from feed_optimization import optimize_feed


DATA_FILE = "synthetic_shrimp_farm_analytics_1000.csv"
COMPARISON_FILE = "feed_strategy_comparison.csv"
ROW_LEVEL_FILE = "feed_strategy_row_level_estimates.csv"

# Assumption for cost estimation (editable)
FEED_COST_INR_PER_KG = 80.0
FEED_COST_INR_PER_GRAM = FEED_COST_INR_PER_KG / 1000.0


def main() -> None:
    df = pd.read_csv(DATA_FILE)

    # Apply optimized feed function row-wise
    df["Optimized_Feed_grams"] = df.apply(
        lambda row: optimize_feed(
            shrimp_average_weight_grams=row["Shrimp_Average_Weight_grams"],
            water_temperature_c=row["Water_Temperature_C"],
            survival_rate_percent=row["Survival_Rate_percent"],
        )[0],
        axis=1,
    )

    # Fit growth model for scenario estimation
    feature_cols = [
        "Feed_Provided_grams",
        "Water_Temperature_C",
        "Salinity_ppt",
        "Survival_Rate_percent",
    ]
    target_col = "Growth_Rate_percent"

    model = LinearRegression()
    model.fit(df[feature_cols], df[target_col])

    x_current = df[feature_cols].copy()
    x_optimized = x_current.copy()
    x_optimized["Feed_Provided_grams"] = df["Optimized_Feed_grams"]

    df["Estimated_Growth_Current"] = model.predict(x_current)
    df["Estimated_Growth_Optimized"] = model.predict(x_optimized)

    # Strategy-level aggregates
    current_avg_feed = df["Feed_Provided_grams"].mean()
    optimized_avg_feed = df["Optimized_Feed_grams"].mean()

    current_total_feed = df["Feed_Provided_grams"].sum()
    optimized_total_feed = df["Optimized_Feed_grams"].sum()

    current_avg_growth = df["Estimated_Growth_Current"].mean()
    optimized_avg_growth = df["Estimated_Growth_Optimized"].mean()

    current_cost = current_total_feed * FEED_COST_INR_PER_GRAM
    optimized_cost = optimized_total_feed * FEED_COST_INR_PER_GRAM

    growth_change_abs = optimized_avg_growth - current_avg_growth
    growth_change_pct = (
        (growth_change_abs / current_avg_growth) * 100 if current_avg_growth != 0 else 0.0
    )
    feed_change_abs = optimized_total_feed - current_total_feed
    feed_change_pct = (feed_change_abs / current_total_feed) * 100 if current_total_feed != 0 else 0.0
    cost_savings = current_cost - optimized_cost
    cost_savings_pct = (cost_savings / current_cost) * 100 if current_cost != 0 else 0.0

    comparison_df = pd.DataFrame(
        [
            {
                "Strategy": "Current",
                "Avg_Feed_grams_per_record": round(current_avg_feed, 2),
                "Total_Feed_kg_1000_records": round(current_total_feed / 1000.0, 2),
                "Estimated_Avg_Growth_Rate_percent": round(current_avg_growth, 3),
                "Estimated_Total_Feed_Cost_INR": round(current_cost, 2),
            },
            {
                "Strategy": "Optimized",
                "Avg_Feed_grams_per_record": round(optimized_avg_feed, 2),
                "Total_Feed_kg_1000_records": round(optimized_total_feed / 1000.0, 2),
                "Estimated_Avg_Growth_Rate_percent": round(optimized_avg_growth, 3),
                "Estimated_Total_Feed_Cost_INR": round(optimized_cost, 2),
            },
            {
                "Strategy": "Change (Optimized - Current)",
                "Avg_Feed_grams_per_record": round(optimized_avg_feed - current_avg_feed, 2),
                "Total_Feed_kg_1000_records": round((optimized_total_feed - current_total_feed) / 1000.0, 2),
                "Estimated_Avg_Growth_Rate_percent": round(growth_change_abs, 3),
                "Estimated_Total_Feed_Cost_INR": round(optimized_cost - current_cost, 2),
            },
        ]
    )

    comparison_df.to_csv(COMPARISON_FILE, index=False)
    df.to_csv(ROW_LEVEL_FILE, index=False)

    print("=== Feed Strategy Comparison ===")
    print(f"Feed cost assumption: INR {FEED_COST_INR_PER_KG:.2f} per kg")
    print(comparison_df.to_string(index=False))
    print("\n=== Key Changes ===")
    print(f"Change in Growth Rate (estimated avg): {growth_change_abs:+.3f} ({growth_change_pct:+.2f}%)")
    print(f"Change in Feed Usage (total): {feed_change_abs:+.2f} g ({feed_change_pct:+.2f}%)")
    print(
        "Estimated Cost Savings: "
        f"INR {cost_savings:,.2f} ({cost_savings_pct:.2f}% reduction)"
        if cost_savings >= 0
        else f"Estimated Cost Increase: INR {abs(cost_savings):,.2f} ({abs(cost_savings_pct):.2f}% increase)"
    )
    print(f"\nSaved: {COMPARISON_FILE}")
    print(f"Saved: {ROW_LEVEL_FILE}")


if __name__ == "__main__":
    main()
