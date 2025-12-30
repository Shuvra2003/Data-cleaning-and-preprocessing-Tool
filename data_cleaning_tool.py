# Data Cleaning & Preprocessing Tool
# This script automates data preprocessing steps including handling missing values,
# removing duplicates, and detecting/removing outliers to prepare the dataset
# for analysis or machine learning.

import pandas as pd
import numpy as np
from scipy import stats

# Load Dataset
# Dataset: student_data.csv
df = pd.read_csv('student_data.csv')
print("Original Data Shape:", df.shape)

# Handling Missing Values

# Option 1: Drop rows with missing values
df_dropped = df.dropna()
print("After dropping rows with missing values:", df_dropped.shape)

# Option 2: Impute missing values

# Numeric columns: fill missing values with mean
numeric_cols = df.select_dtypes(include=np.number).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Categorical columns: fill missing values with mode
categorical_cols = df.select_dtypes(include='object').columns
for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

print("After imputing missing values:", df.shape)

# Removing Duplicates
df = df.drop_duplicates()
print("After removing duplicate rows:", df.shape)

# Outlier Detection and Removal
# Using Z-score method for numeric columns
# Outliers are defined as rows where any numeric value has a Z-score > 3
z_scores = np.abs(stats.zscore(df[numeric_cols]))
df_cleaned = df[(z_scores < 3).all(axis=1)]
print("After removing outliers:", df_cleaned.shape)

# Save the cleaned dataset
df_cleaned.to_csv('cleaned_student_data.csv', index=False)
print("Cleaned dataset saved as 'cleaned_student_data.csv'")

