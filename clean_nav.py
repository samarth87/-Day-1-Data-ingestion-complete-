import pandas as pd

df = pd.read_csv("data/raw/nav_history.csv")

print(df.columns)

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Sort by amfi_code and date
df = df.sort_values(["amfi_code", "date"])

# Forward fill NAV values within each fund
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Remove duplicates
df = df.drop_duplicates()

# Keep only valid NAV values
df = df[df["nav"] > 0]

# Save cleaned file
df.to_csv(
    "data/processed/nav_history.csv",
    index=False
)

print("NAV history cleaned successfully")
print("Rows:", len(df))