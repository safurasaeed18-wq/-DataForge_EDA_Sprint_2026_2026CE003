# Practical 2 - Excel Data Cleaning and Quality Checks
Student ID: [2026CE003]
Name: [SAFURA SAEED MULLA]
Dataset: dataset_raw.csv

## Problem Statement
The task was to clean the raw dataset by handling duplicates, checking for blank cells, and formatting data types. This is important to ensure data accuracy and reliability before starting any analysis.

## Procedure
1. Saved the raw dataset as `p2_excel_cleaning.xlsx`.
2. Converted the data range into an official Excel Table.
3. Identified and removed duplicate rows.
4. Checked for blank cells across columns using filters and formulas.
5. Corrected data types for date and numeric columns.
6. Documented findings in a 'Quality_Audit' sheet.
7. Exported the cleaned data as a CSV file.

## Outputs Created
- p2_excel_cleaning.xlsx
- excel_cleaned.csv
- Quality_Audit sheet details.

## Observations
1. **What is one row in this dataset representing?**
   Each row represents a single individual sales transaction.

2. **Which columns look numerical, categorical, and date/time?**
   - Numerical: Sales, Postal Code.
   - Categorical: Order ID, Ship Mode, Customer Name, Segment, Country, City, State, Region, Product ID, Category, Sub-Category, Product Name.
   - Date/Time: Order Date, Ship Date.

3. **What can go wrong if a team starts analysis without a data dictionary?**
   Misinterpretation of fields, inconsistent data handling, and wasted time due to ambiguity.

## Conclusion
Data cleaning is a critical step in the EDA process as it ensures the integrity of insights generated for business decisions.