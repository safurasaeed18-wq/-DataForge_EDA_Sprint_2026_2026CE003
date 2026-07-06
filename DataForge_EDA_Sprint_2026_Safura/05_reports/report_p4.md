# Practical 4 - Power BI Power Query Cleaning Pipeline
Student ID:2026CE003  
Name:SAFURA SAEED MULLA  
Dataset: dataset_raw.csv  

## Problem Statement

The task was to import the raw dataset into Power BI and clean it using Power Query. The data was transformed by promoting headers, correcting data types, creating a conditional column, extracting date fields, and preparing a reusable ETL pipeline for future data refreshes.

## Procedure

1. Imported `dataset_raw.csv` into Power BI Desktop.
2. Opened Power Query Editor.
3. Promoted the first row as column headers.
4. Checked and corrected the data types of all columns.
5. Removed obvious data errors where necessary.
6. Created a conditional column (Profit Status/Order Size).
7. Extracted a date column (Year/Month) from the Order Date.
8. Applied the changes and loaded the cleaned data into Power BI.
9. Saved the Power BI file and copied the Advanced Editor (M Code).

## Outputs Created

- p4_power_query_pipeline.pbix
- p4_power_query_m_code.txt

## Observations

### 1. How is Power Query different from manual Excel cleaning?

Power Query automates the data cleaning process by saving each transformation as reusable steps. Unlike manual Excel cleaning, the same cleaning process can be applied automatically whenever new data is imported. It saves time, reduces manual effort, minimizes errors, and ensures consistent results.

### 2. Which transformation would save time when new CSV data arrives?

Transformations such as promoting headers, changing data types, removing errors, creating conditional columns, and extracting date fields save time. These steps are automatically applied whenever a new CSV file is loaded or refreshed, eliminating the need to repeat the cleaning process manually.
