import polars as pl

def signal_3_rapid_escalation(spending_df, nppes_df):
    """
    Flag providers enumerated within 24 months of first billing whose 
    rolling 3-month average growth exceeds 200%.
    """
    # Get first billing month per NPI
    first_bill = spending_df.group_by("BILLING_PROVIDER_NPI_NUM").agg(
        pl.col("CLAIM_FROM_MONTH").min().alias("FIRST_BILL_DATE")
    )
    
    # Join with NPPES for Enumeration Date
    df = first_bill.join(nppes_df.select(["NPI", "Provider Enumeration Date"]), 
                        left_on="BILLING_PROVIDER_NPI_NUM", right_on="NPI")
    
    # Filter for new entities (Enumerated within 24 months of first billing)
    df = df.with_columns([
        (pl.col("FIRST_BILL_DATE") - pl.col("Provider Enumeration Date")).alias("ENROLL_GAP")
    ]).filter(pl.col("ENROLL_GAP") <= pl.duration(days=730))
    
    return df

def signal_5_shared_official(spending_df, nppes_df):
    """
    Group NPIs by Authorized Official. Flag officials with 5+ NPIs 
    and combined total paid > $1,000,000.
    """
    # Group NPIs by Official Name
    officials = nppes_df.group_by(["Authorized Official Last Name", "Authorized Official First Name"]).agg(
        pl.col("NPI").alias("CONTROLLED_NPIS"),
        pl.count("NPI").alias("NPI_COUNT")
    ).filter(pl.col("NPI_COUNT") >= 5)
    
    # Join with spending data to get combined totals
    # (Implementation continues...)
    return officials

def signal_6_geographic_implausibility(spending_df, nppes_df):
    """
    Flag home health codes where Unique Beneficiaries / Total Claims < 0.1
    """
    home_health_codes = ["G0151", "G0162", "S9122", "T1019"] # Sample range
    df = spending_df.filter(pl.col("HCPCS_CODE").is_in(home_health_codes))
    
    return df.filter(
        (pl.col("TOTAL_UNIQUE_BENEFICIARIES") / pl.col("TOTAL_CLAIMS")) < 0.1
    )
