# Data Cleaning & Preprocessing Project

## Overview
This project automates **data preprocessing tasks** including handling missing values, removing duplicates, and detecting/removing outliers. Cleaned data is ready for **analysis or machine learning models**.

## Dataset
- File: `student_data.csv`
- Contains student records with numeric and categorical columns.
- Includes missing values, duplicates, and outliers to demonstrate preprocessing.

## Steps Implemented
1. **Handling Missing Values**
   - Numeric columns filled with mean.
   - Categorical columns filled with mode.
2. **Duplicate Removal**
   - All duplicate rows are removed.
3. **Outlier Detection**
   - Z-score method used for numeric columns.
   - Rows with Z-score > 3 are removed.
4. **Saving Cleaned Data**
   - Cleaned dataset saved as `cleaned_student_data.csv`.

## Libraries Used
- Pandas
- NumPy
- SciPy

## How to Use
1. Clone this repository.
2. Ensure Python and required libraries are installed (`pandas`, `numpy`, `scipy`).
3. Run the Python module:
```bash
python data_cleaning_tool.py
