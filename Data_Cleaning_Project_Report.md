# DATA CLEANING IN EXCEL/PYTHON

## 1. Introduction
Data cleaning is the process of identifying and correcting inaccurate, incomplete, duplicated, or inconsistent data. This project demonstrates data cleaning using Python and the pandas library.

## 2. Objective
The objective of this project is to clean a small student-performance dataset by:
- Handling missing values
- Removing duplicate records
- Standardizing inconsistent text
- Correcting formatting and data types
- Producing a clean and organized dataset

## 3. Tools Used
- Python
- pandas
- Microsoft Excel
- CSV files

## 4. Dataset Description
The sample dataset contains student information including Student ID, Name, Age, Department, Marks, Attendance, and Email.

The original dataset was intentionally created with common data-quality problems so that the cleaning process could be demonstrated.

## 5. Problems Identified
1. Missing Age value for Ravi.
2. Missing Attendance value for Priya.
3. Missing Marks value for Sneha.
4. Duplicate record for Student ID 105.
5. Inconsistent Department values: Mechanical, mechanical, MECHANICAL, and Mech.
6. Attendance was stored in mixed formats such as 85% and 85.
7. Numeric columns required type conversion.

## 6. Cleaning Steps

### Step 1: Load and inspect the dataset
The CSV file was loaded using pandas. The dataset was inspected for missing values, duplicate records, and data types.

### Step 2: Remove duplicate records
The repeated record for Student ID 105 was removed. Student_ID was used as the unique identifier.

### Step 3: Standardize department names
Values such as mechanical, MECHANICAL, and Mech were converted to the consistent value Mechanical.

### Step 4: Standardize attendance
The percentage symbol was removed from values such as 85%, and the column was converted to numeric format.

### Step 5: Convert numeric columns
Age and Marks were converted to numeric data types.

### Step 6: Handle missing values
Missing Age, Marks, and Attendance values were replaced using the median of their respective columns. Median imputation was selected because it is simple and less sensitive to extreme values.

### Step 7: Validate the cleaned dataset
The final dataset was checked for missing values and duplicate Student IDs.

## 7. Before and After Summary

| Issue | Before Cleaning | After Cleaning |
|---|---|---|
| Duplicate Student ID | Student 105 repeated | Duplicate removed |
| Department formatting | Multiple formats | Mechanical |
| Attendance | 85%, 90%, 85 | Numeric values |
| Missing Age | 1 value | Filled with median |
| Missing Marks | 1 value | Filled with median |
| Missing Attendance | 1 value | Filled with median |

## 8. Cleaned Dataset
The cleaned dataset contains 7 unique student records with standardized formatting and completed key fields.

## 9. Conclusion
The project demonstrates how data-cleaning techniques can improve the quality and consistency of a dataset. Using pandas, duplicate records were removed, missing values were handled, inconsistent text was standardized, and formatting issues were corrected. The resulting dataset is organized and ready for further analysis.

## 10. Files Included
- messy_student_data.csv — original dataset with data-quality problems
- cleaned_student_data.csv — cleaned dataset
- data_cleaning.py — Python pandas cleaning program
- data_cleaning_project.xlsx — Excel workbook containing Raw Data, Cleaned Data, and Cleaning Log
