import pandas as pd


INPUT_FILE = "synthetic_shrimp_farm_analytics_1000.csv"
CLEANED_FILE = "synthetic_shrimp_farm_analytics_1000_cleaned.csv"
NORMALIZED_FILE = "synthetic_shrimp_farm_analytics_1000_cleaned_normalized.csv"


def iqr_bounds(series: pd.Series) -> tuple[float, float]:
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return lower, upper


def main() -> None:
    # 1) Load dataset
    df = pd.read_csv(INPUT_FILE)

    # 2) Check missing values
    missing_before = df.isna().sum()

    # 3) Fill missing values using median (numeric columns only)
    numeric_cols = df.select_dtypes(include="number").columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
    missing_after = df.isna().sum()

    # 4) Detect and remove outliers using IQR for selected columns
    outlier_cols = ["Feed_Provided_grams", "Growth_Rate_percent"]
    outlier_masks = []
    outlier_counts = {}

    for col in outlier_cols:
        lower, upper = iqr_bounds(df[col])
        mask = (df[col] < lower) | (df[col] > upper)
        outlier_masks.append(mask)
        outlier_counts[col] = int(mask.sum())

    combined_outlier_mask = outlier_masks[0]
    for mask in outlier_masks[1:]:
        combined_outlier_mask = combined_outlier_mask | mask

    rows_before = len(df)
    cleaned_df = df.loc[~combined_outlier_mask].copy()
    rows_after = len(cleaned_df)
    rows_removed = rows_before - rows_after

    # 5) Normalize numeric columns if needed
    # We normalize when scales are notably different (range ratio > 10).
    cleaned_numeric_cols = cleaned_df.select_dtypes(include="number").columns
    ranges = cleaned_df[cleaned_numeric_cols].max() - cleaned_df[cleaned_numeric_cols].min()
    non_zero_ranges = ranges[ranges > 0]
    needs_normalization = False
    if not non_zero_ranges.empty:
        needs_normalization = (non_zero_ranges.max() / non_zero_ranges.min()) > 10

    normalized_df = cleaned_df.copy()
    if needs_normalization:
        for col in cleaned_numeric_cols:
            col_min = cleaned_df[col].min()
            col_max = cleaned_df[col].max()
            if col_max > col_min:
                normalized_df[col] = (cleaned_df[col] - col_min) / (col_max - col_min)
            else:
                normalized_df[col] = 0.0

    # 6) Display cleaned dataset summary and save outputs
    cleaned_df.to_csv(CLEANED_FILE, index=False)
    normalized_df.to_csv(NORMALIZED_FILE, index=False)

    print("=== Data Cleaning Summary ===")
    print(f"Input file: {INPUT_FILE}")
    print(f"Initial rows: {rows_before}")
    print("\nMissing values before fill:")
    print(missing_before.to_string())
    print("\nMissing values after median fill:")
    print(missing_after.to_string())
    print("\nOutlier counts (IQR method):")
    for col in outlier_cols:
        print(f"- {col}: {outlier_counts[col]}")
    print(f"Rows removed (outlier in any selected column): {rows_removed}")
    print(f"Rows remaining after cleaning: {rows_after}")
    print(f"\nNormalization needed: {needs_normalization}")
    print(f"Cleaned dataset saved to: {CLEANED_FILE}")
    print(f"Normalized dataset saved to: {NORMALIZED_FILE}")
    print("\nCleaned dataset describe():")
    print(cleaned_df.describe(include="all").to_string())


if __name__ == "__main__":
    main()
