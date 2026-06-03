import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

nav = pd.read_csv("data/processed/nav_history.csv")
trans = pd.read_csv("data/processed/investor_transactions.csv")
perf = pd.read_csv("data/processed/scheme_performance.csv")

nav.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

trans.to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

perf.to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("All tables loaded successfully")