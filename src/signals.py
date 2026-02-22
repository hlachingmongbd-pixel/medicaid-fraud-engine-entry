import polars as pl

def signal_1_excluded_billing(df):
    # Definition: BILLING matches NPI in LEIE where EXCLDATE < CLAIM_FROM_MONTH
    return df.filter(
        (pl.col("EXCLDATE").is_not_null()) & 
        (pl.col("EXCLDATE") < pl.col("CLAIM_FROM_MONTH"))
    )

def signal_2_billing_outlier(df):
    # Definition: Above 99th percentile of taxonomy+state peer group
    return df.with_columns([
        pl.col("TOTAL_PAID").quantile(0.99).over(["taxonomy_code", "state"]).alias("p99")
    ]).filter(pl.col("TOTAL_PAID") > pl.col("p99"))

def signal_4_workforce_impossibility(df):
    # Definition: Claims per hour > 6 (Organization)
    # (TOTAL_CLAIMS / 22 / 8) > 6
    return df.filter(
        (pl.col("entity_type") == "organization") &
        ((pl.col("TOTAL_CLAIMS") / 22 / 8) > 6)
    )
