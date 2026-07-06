# Practical 8 - Python Cleaning, Type Conversion and Feature Engineering
Student ID:2026CE003 
Name:SAFURA SAEED MULLA 
Dataset:dataset_raw.csv

## Problem Statement

The objective of this practical was to clean the dataset, perform type conversion, handle missing values and duplicate records, and create useful engineered features for better business analysis. Feature engineering helps convert raw data into meaningful information for reporting and decision-making.

---

## Procedure

1. Loaded the dataset using Pandas.
2. Removed duplicate records from the dataset.
3. Filled missing categorical values with "Unknown".
4. Filled missing numerical values using the median.
5. Converted the **Order Date** column into datetime format and extracted **Order_Month** and **Order_Year**.
6. Created new features: **Profit_Status**, **Discount_Band**, and **Profit_Margin**.
7. Generated a feature summary table using groupby.
8. Exported the cleaned dataset as **dataforge_cleaned.csv**.

---

## Outputs Created

- Notebook: `04_python/notebooks/08_cleaning_features.ipynb`
- Script: `04_python/scripts/clean_dataset.py`
- Cleaned Dataset: `01_data/processed/dataforge_cleaned.csv`
- Feature Summary Table
- Engineered Features:
  - Profit_Status
  - Discount_Band
  - Order_Month
  - Order_Year
  - Profit_Margin

---

## Observations

**Q1. What cleaning decision could affect business conclusions?**

Missing numeric values were replaced using the median to reduce the effect of outliers. Different methods of handling missing values can change business insights and analysis results.

**Q2. Which engineered feature is most useful and why?**

The **Profit_Status** feature is the most useful because it quickly identifies whether an order is profitable or loss-making, making business analysis and decision-making easier.

---

## Conclusion

The dataset was successfully cleaned and transformed into an analysis-ready dataset. Feature engineering improved the dataset by creating meaningful business features, making future dashboards and analytical models more effective.