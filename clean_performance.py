import pandas as pd

df = pd.read_csv(
    "data/raw/scheme_performance.csv"
)

print(df.columns)

# Convert return columns to numeric

return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

for col in return_cols:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# Find expense ratio anomalies

anomalies = df[
    (df["expense_ratio_pct"] < 0.1)
    |
    (df["expense_ratio_pct"] > 2.5)
]

print("\nExpense Ratio Anomalies:")
print(anomalies)

# Remove duplicate rows
df = df.drop_duplicates()

# Save cleaned file
df.to_csv(
    "data/processed/scheme_performance.csv",
    index=False
)

print("\nCleaning completed")
print("Rows:", len(df))