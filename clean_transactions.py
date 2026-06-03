import pandas as pd

df = pd.read_csv(
    "data/raw/investor_transactions.csv"
)

print(df.columns)

# Convert date
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

# Standardize transaction type
df["transaction_type"] = (
    df["transaction_type"]
    .astype(str)
    .str.strip()
    .str.upper()
)

mapping = {
    "SIP": "SIP",
    "LUMPSUM": "Lumpsum",
    "REDEMPTION": "Redemption"
}

df["transaction_type"] = (
    df["transaction_type"].map(mapping)
)

# Validate amount
df = df[df["amount_inr"] > 0]

# Validate KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .astype(str)
    .str.upper()
)

valid_kyc = ["YES", "NO"]

df = df[
    df["kyc_status"].isin(valid_kyc)
]

# Remove duplicates
df = df.drop_duplicates()

df.to_csv(
    "data/processed/investor_transactions.csv",
    index=False
)

print("Transactions cleaned successfully")
print("Rows:", len(df))