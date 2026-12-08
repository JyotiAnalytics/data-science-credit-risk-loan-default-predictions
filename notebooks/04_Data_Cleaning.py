import numpy as np
import pandas as pd
import os

import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv(r"data\Loan_default.csv")

print("Original Shape:", df.shape)

# check missing values
missing = df.isnull().sum()

print(missing[missing > 0])


# Handle Missing Values
#For numerical columns, use median imputation.

#For categorical columns, use mode imputation.

# Numerical Columns
numeric_cols = df.select_dtypes(include=np.number).columns
for col in numeric_cols:    
    df[col] = df[col].fillna(df[col].median())

# Categorical Columns
categorical_cols = df.select_dtypes(include="object").columns
for col in categorical_cols:    
    df[col] = df[col].fillna(df[col].mode()[0])
print("Missing Values Handled Successfully!")



# Remove Duplicate Records

print("Before Removing Duplicates:", df.shape)
df = df.drop_duplicates()
print("After Removing Duplicates:", df.shape)


# Check Duplicate Loan IDs

print("Duplicate Loan IDs:", df["LoanID"].duplicated().sum())



# Check Invalid Values
print("Age Minimum:", df["Age"].min())
print("Age Maximum:", df["Age"].max())
print("Income Minimum:", df["Income"].min())
print("Loan Amount Minimum:", df["LoanAmount"].min())
print("Credit Score Minimum:", df["CreditScore"].min())
print("Credit Score Maximum:", df["CreditScore"].max())


# Check Target Values
print(df["Default"].value_counts())
print("Unique Target Values:", df["Default"].unique())


#Expected target values:[0 1]

# Check Data Types
print(df.dtypes)


# Final Missing Value Check
print("Total Missing Values:", df.isnull().sum().sum())


# Save Cleaned Dataset
os.makedirs("data/processed", exist_ok=True)
df.to_csv(    "data/processed/cleaned_loan_data.csv",    index=False)
print("Cleaned Dataset Saved Successfully!")
print("Final Shape:", df.shape)


