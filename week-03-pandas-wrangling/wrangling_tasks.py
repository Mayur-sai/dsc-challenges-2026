"""
wrangling_tasks.py — Production Data Wrangling with Pandas at Scale
Data Science Club (DSC KLE) — Sprint Challenge Week 3

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - optimize_memory(df)
   - clean_and_impute(df)
   - build_device_pivot(df)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_wrangling.py -v
"""

from typing import Tuple
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FE26BCS149"  # e.g., "01FE25BCS122"


def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:
    """
    Downcast numerical types and convert low-cardinality strings to 'category'
    to achieve at least 40% memory reduction.
    
    Operations required:
    - Downcast float64 columns ('temperature', 'voltage') to 'float32'
    - Downcast int64 column ('error_code') to 'int16'
    - Convert object string columns ('status', 'operating_mode') to 'category'
    
    Args:
        df (pd.DataFrame): Raw unoptimized DataFrame
        
    Returns:
        Tuple[pd.DataFrame, float]: (optimized_dataframe, percentage_memory_reduction)
    """
    # TODO: 
def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:
    before = df.memory_usage(deep=True).sum()

    df = df.copy()
    df[["temperature", "voltage"]] = df[["temperature", "voltage"]].astype("float32")
    df["error_code"] = df["error_code"].astype("int16")
    df[["status", "operating_mode"]] = df[["status", "operating_mode"]].astype("category")

    after = df.memory_usage(deep=True).sum()
    reduction = (before - after) / before * 100

    return df, float(reduction)

import pandas as pd

def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and impute dirty telemetry records without data leakage:
    1. Parse 'timestamp' into datetime64 objects using pd.to_datetime(..., format='mixed').
    2. Normalize 'status' column to uppercase (e.g. 'online' -> 'ONLINE').
    3. Drop exact duplicate records.
    4. Impute missing 'temperature' by forward-filling (ffill) within each device_id group.
       Any remaining leading NaNs should be filled with the overall temperature median.
    5. Impute missing 'voltage' using the median voltage per device_id.

    Args:
        df (pd.DataFrame): Input DataFrame

    Returns:
        pd.DataFrame: Cleaned DataFrame with 0 missing values and no duplicates.
    """
    df = df.copy()

    df["timestamp"] = pd.to_datetime(df["timestamp"], format="mixed")
    df["status"] = df["status"].str.strip().str.upper()
    df = df.drop_duplicates()

    df["temperature"] = df.groupby("device_id")["temperature"].ffill()
    df["temperature"] = df["temperature"].fillna(df["temperature"].median())

    df["voltage"] = df["voltage"].fillna(
        df.groupby("device_id")["voltage"].transform("median")
    )
    df["voltage"] = df["voltage"].fillna(df["voltage"].median())

    return df.reset_index(drop=True)


def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:
    """
    Construct a summary pivot table:
    - Index: 'operating_mode'
    - Columns: 'status'
    - Values: 'temperature'
    - Aggregation function: 'mean' (rounded to 2 decimal places)
    - Fill any missing combinations with 0.0
    
    Args:
        df (pd.DataFrame): Cleaned telemetry DataFrame
        
    Returns:
        pd.DataFrame: Pivot table DataFrame
    """
    # TODO: 

    pivot_table = pd.pivot_table(

        df,
        values="temperature",
        index="operating_mode",
        columns="status",
        aggfunc="mean",
        fill_value=0

    )

    return pivot_table.round(2)