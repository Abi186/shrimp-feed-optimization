import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


DATA_FILE = "synthetic_shrimp_farm_analytics_1000.csv"
HEATMAP_FILE = "correlation_heatmap.png"
FEED_GROWTH_FILE = "feed_vs_growth_scatter.png"
WSI_SURVIVAL_FILE = "wsi_vs_survival_scatter.png"
SUMMARY_FILE = "analysis_summary.txt"
POND_RANKING_FILE = "pond_performance_ranking.csv"


def add_trendline(x: pd.Series, y: pd.Series, color: str = "black") -> None:
    coeffs = np.polyfit(x, y, deg=1)
    poly = np.poly1d(coeffs)
    x_vals = np.linspace(float(x.min()), float(x.max()), 100)
    y_vals = poly(x_vals)
    plt.plot(x_vals, y_vals, color=color, linewidth=2, label="Trend line")


def main() -> None:
    df = pd.read_csv(DATA_FILE)
    numeric_df = df.select_dtypes(include="number")

    # 1) Correlation heatmap of numeric variables
    corr = numeric_df.corr(method="pearson")
    plt.figure(figsize=(11, 8))
    img = plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1, aspect="auto")
    plt.colorbar(img, fraction=0.046, pad=0.04, label="Pearson correlation")
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=60, ha="right")
    plt.yticks(range(len(corr.index)), corr.index)
    plt.title("Correlation Heatmap (Numeric Variables)")
    plt.tight_layout()
    plt.savefig(HEATMAP_FILE, dpi=220)
    plt.close()

    # 2) Feed vs Growth scatter plot
    plt.figure(figsize=(8, 5.5))
    plt.scatter(
        df["Feed_Provided_grams"],
        df["Growth_Rate_percent"],
        alpha=0.55,
        s=20,
        color="#1f77b4",
    )
    add_trendline(df["Feed_Provided_grams"], df["Growth_Rate_percent"], color="#d62728")
    plt.xlabel("Feed Provided (grams)")
    plt.ylabel("Growth Rate (%)")
    plt.title("Feed vs Growth")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FEED_GROWTH_FILE, dpi=220)
    plt.close()

    # 3) Water Stress Index vs Survival Rate plot
    plt.figure(figsize=(8, 5.5))
    plt.scatter(
        df["Water_Stress_Index"],
        df["Survival_Rate_percent"],
        alpha=0.55,
        s=20,
        color="#2ca02c",
    )
    add_trendline(df["Water_Stress_Index"], df["Survival_Rate_percent"], color="#ff7f0e")
    plt.xlabel("Water Stress Index")
    plt.ylabel("Survival Rate (%)")
    plt.title("Water Stress Index vs Survival Rate")
    plt.legend()
    plt.tight_layout()
    plt.savefig(WSI_SURVIVAL_FILE, dpi=220)
    plt.close()

    # 4) Top 3 factors affecting growth rate (by absolute Pearson correlation)
    growth_corr = corr["Growth_Rate_percent"].drop(labels=["Growth_Rate_percent"])
    top3 = growth_corr.reindex(growth_corr.abs().sort_values(ascending=False).index).head(3)

    # 5) Best pond based on average Pond Performance Score
    pond_ranking = (
        df.groupby("Pond_ID", as_index=False)["Pond_Performance_Score"]
        .mean()
        .sort_values("Pond_Performance_Score", ascending=False)
    )
    pond_ranking["Pond_Performance_Score"] = pond_ranking["Pond_Performance_Score"].round(3)
    pond_ranking.to_csv(POND_RANKING_FILE, index=False)
    best_pond = pond_ranking.iloc[0]

    with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
        f.write("Shrimp Farm Analytics Summary\n")
        f.write("============================\n\n")
        f.write(f"Dataset: {DATA_FILE}\n")
        f.write(f"Rows: {len(df)}\n")
        f.write(f"Columns: {len(df.columns)}\n\n")

        f.write("Top 3 factors affecting Growth_Rate_percent (absolute Pearson correlation):\n")
        for idx, (feature, value) in enumerate(top3.items(), start=1):
            direction = "positive" if value >= 0 else "negative"
            f.write(f"{idx}. {feature}: {value:.4f} ({direction})\n")
        f.write("\n")

        f.write("Best pond based on average Pond_Performance_Score:\n")
        f.write(
            f"- {best_pond['Pond_ID']} with average score {best_pond['Pond_Performance_Score']:.3f}\n\n"
        )

        f.write("Output files generated:\n")
        f.write(f"- {HEATMAP_FILE}\n")
        f.write(f"- {FEED_GROWTH_FILE}\n")
        f.write(f"- {WSI_SURVIVAL_FILE}\n")
        f.write(f"- {POND_RANKING_FILE}\n")

    print("Generated files:")
    print("-", HEATMAP_FILE)
    print("-", FEED_GROWTH_FILE)
    print("-", WSI_SURVIVAL_FILE)
    print("-", POND_RANKING_FILE)
    print("-", SUMMARY_FILE)
    print("\nTop 3 growth factors:")
    for i, (feature, value) in enumerate(top3.items(), start=1):
        print(f"{i}. {feature}: {value:.4f}")
    print(
        f"\nBest pond: {best_pond['Pond_ID']} "
        f"(avg Pond_Performance_Score={best_pond['Pond_Performance_Score']:.3f})"
    )


if __name__ == "__main__":
    main()
