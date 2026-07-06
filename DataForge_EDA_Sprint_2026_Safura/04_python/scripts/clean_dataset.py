
import pandas as pd
import numpy as np

def clean_data(df):

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing categorical values
    cat_cols = df.select_dtypes(include="object").columns
    for col in cat_cols:
        df[col] = df[col].fillna("Unknown")

    # Fill missing numeric values
    num_cols = df.select_dtypes(include=["int64", "float64"]).columns
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    # Convert date columns (if present)
    if "Order Date" in df.columns:
        df["Order Date"] = pd.to_datetime(df["Order Date"])
        df["Order_Month"] = df["Order Date"].dt.month_name()
        df["Order_Year"] = df["Order Date"].dt.year

    return df
