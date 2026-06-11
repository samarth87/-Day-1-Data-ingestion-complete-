from data_cleaning import *
from etl_pipeline import *
from eda_analysis import *

print("Starting Pipeline...")

# Run cleaning
clean_data()

# Run ETL
run_etl()

# Run analysis
run_analysis()

print("Pipeline Completed Successfully")