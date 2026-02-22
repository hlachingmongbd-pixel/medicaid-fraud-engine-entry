# Medicaid Provider Fraud Signal Detection Engine

## Overview
This engine is built to process the HHS Medicaid Provider Spending dataset (227M rows) using a high-performance **Polars/Rust** architecture. 

## Technical Strategy
- **Lazy Loading:** Using `pl.scan_parquet` to handle 2.9GB of data on standard memory.
- **Signal Logic:** Standardized window functions for 99th percentile outlier detection and rolling growth rates.

## Setup
```bash
./setup.sh
./run.sh
```
