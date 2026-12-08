import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

# Load Dataset

df = pd.read_csv(r"data\Loan_default.csv")

print("Dataset Loaded Successfully!")


# Missing Values

missing_values = df.isnull().sum()

print(missing_values)

# Missing Percentage

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage)

missing_report = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().sum() / len(df)) * 100
})

print(missing_report[missing_report["Missing_Count"] > 0])

plt.figure(figsize=(12, 6))

sns.heatmap(df.isnull(), cbar=False)

plt.title("Missing Values Heatmap")

plt.show()

# Total Duplicate Records

print("Total Duplicates:", df.duplicated().sum())

print("Duplicate Loan IDs:", df["LoanID"].duplicated().sum())

print("Unique Loan IDs:", df["LoanID"].nunique())


cleaning_report = pd.DataFrame({
    "Data_Type": df.dtypes,
    "Missing_Values": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().sum() / len(df)) * 100,
    "Unique_Values": df.nunique(),
    "Duplicate_Values": df.duplicated().sum()
})

print(cleaning_report)

import os

os.makedirs("reports", exist_ok=True)

cleaning_report.to_csv(
    "reports/data_cleaning_report.csv"
)

print("Cleaning Report Saved Successfully!")