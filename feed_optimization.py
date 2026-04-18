from __future__ import annotations


def optimize_feed(
    shrimp_average_weight_grams: float,
    water_temperature_c: float,
    survival_rate_percent: float,
) -> tuple[float, str]:
    """
    Recommend feed (grams) using the requested domain rules.

    Base feed:
        18% of shrimp weight * 100
    """
    base_feed_grams = 0.18 * shrimp_average_weight_grams * 100
    recommended_feed_grams = base_feed_grams
    adjustments: list[str] = []

    if shrimp_average_weight_grams < 5:
        recommended_feed_grams *= 1.20
        adjustments.append("Weight is below 5g, so feed is increased by 20%.")

    if shrimp_average_weight_grams > 15:
        recommended_feed_grams *= 0.90
        adjustments.append("Weight is above 15g, so feed is reduced by 10%.")

    if water_temperature_c > 32:
        recommended_feed_grams *= 0.85
        adjustments.append("Water temperature is above 32C, so feed is reduced by 15%.")

    if survival_rate_percent < 80:
        recommended_feed_grams *= 0.90
        adjustments.append("Survival rate is below 80%, so feed is reduced by 10%.")

    recommended_feed_grams = round(recommended_feed_grams, 2)

    if adjustments:
        explanation = (
            f"Base feed is {base_feed_grams:.2f} g. "
            + " ".join(adjustments)
            + f" Final recommended feed is {recommended_feed_grams:.2f} g."
        )
    else:
        explanation = (
            f"Base feed is {base_feed_grams:.2f} g. "
            f"No rule-based adjustments were applied. "
            f"Final recommended feed is {recommended_feed_grams:.2f} g."
        )

    return recommended_feed_grams, explanation


def run_sample_tests() -> None:
    sample_cases = [
        {
            "case": "Case 1",
            "Shrimp_Average_Weight_grams": 3.8,
            "Water_Temperature_C": 30.2,
            "Survival_Rate_percent": 91.0,
        },
        {
            "case": "Case 2",
            "Shrimp_Average_Weight_grams": 18.0,
            "Water_Temperature_C": 31.0,
            "Survival_Rate_percent": 89.5,
        },
        {
            "case": "Case 3",
            "Shrimp_Average_Weight_grams": 11.2,
            "Water_Temperature_C": 33.1,
            "Survival_Rate_percent": 90.0,
        },
        {
            "case": "Case 4",
            "Shrimp_Average_Weight_grams": 9.5,
            "Water_Temperature_C": 29.4,
            "Survival_Rate_percent": 76.0,
        },
        {
            "case": "Case 5",
            "Shrimp_Average_Weight_grams": 16.8,
            "Water_Temperature_C": 33.8,
            "Survival_Rate_percent": 74.0,
        },
    ]

    print("Feed Optimization - 5 Sample Cases")
    print("==================================")
    for sample in sample_cases:
        rec_feed, explanation = optimize_feed(
            shrimp_average_weight_grams=sample["Shrimp_Average_Weight_grams"],
            water_temperature_c=sample["Water_Temperature_C"],
            survival_rate_percent=sample["Survival_Rate_percent"],
        )

        print(f"\n{sample['case']}")
        print(
            "Input -> "
            f"Weight: {sample['Shrimp_Average_Weight_grams']} g, "
            f"Temp: {sample['Water_Temperature_C']} C, "
            f"Survival: {sample['Survival_Rate_percent']}%"
        )
        print(f"Recommended Feed_grams: {rec_feed}")
        print(f"Explanation: {explanation}")


if __name__ == "__main__":
    run_sample_tests()
