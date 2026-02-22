import polars as pl
import os

def load_spending_data(path):
    return pl.scan_parquet(path)

def load_leie_data(path):
    # LEIE uses specific encoding and header names
    return pl.read_csv(path, encoding="latin-1", infer_schema_length=0)

def load_nppes_data(path):
    # NPPES is large, use scan_csv with specific column selection
    return pl.scan_csv(path, infer_schema_length=0)

def join_all(spending, leie, nppes):
    # Signal 1 join
    s1_join = spending.join(leie, left_on="BILLING_PROVIDER_NPI_NUM", right_on="NPI", how="left")
    
    # Standard profile join
    full_join = s1_join.join(nppes, left_on="BILLING_PROVIDER_NPI_NUM", right_on="NPI", how="inner")
    
    return full_join
