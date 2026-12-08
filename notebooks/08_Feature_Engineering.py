# Import Libraries & Load Dataset

import os
import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv(
    r"data\processed\outlier_treated_loan_data.csv"
)

print("Dataset Loaded Successfully!")
print("Shape:", df.shape)


#Create Loan-to-Income Ratio
#Loan-to-Income Ratio = LoanAmount / Income

df["LoanToIncomeRatio"] = (    df["LoanAmount"] / df["Income"].replace(0, np.nan))
print(df[["LoanAmount", "Income", "LoanToIncomeRatio"]].head())


# Create Monthly Loan Payment

df["MonthlyLoanPayment"] = (
    df["LoanAmount"] / df["LoanTerm"].replace(0, np.nan)
)

print(df[["LoanAmount", "LoanTerm", "MonthlyLoanPayment"]].head())

# Create Debt-to-Income Risk Categories

df["DTIRiskCategory"] = pd.cut(
    df["DTIRatio"],
    bins=[-np.inf, 0.2, 0.4, 0.6, np.inf],
    labels=["Low", "Medium", "High", "Very High"]
)

print(df["DTIRiskCategory"].value_counts())

# Create Age Groups

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 25, 35, 45, 55, np.inf],
    labels=[
        "Young",
        "Early Career",
        "Mid Career",
        "Senior",
        "Older"
    ]
)

print(df["AgeGroup"].value_counts())

# Create Employment Experience Groups

df["EmploymentExperience"] = pd.cut(
    df["MonthsEmployed"],
    bins=[-1, 12, 36, 60, np.inf],
    labels=[
        "Beginner",
        "Intermediate",
        "Experienced",
        "Highly Experienced"
    ]
)

print(df["EmploymentExperience"].value_counts())

#  Create Credit Score Categories

df["CreditRiskCategory"] = pd.cut(
    df["CreditScore"],
    bins=[-np.inf, 580, 670, 740, 800, np.inf],
    labels=[
        "Poor",
        "Fair",
        "Good",
        "Very Good",
        "Excellent"
    ]
)

print(df["CreditRiskCategory"].value_counts())

# Create Interest Rate Categories

df["InterestRateCategory"] = pd.cut(
    df["InterestRate"],
    bins=[-np.inf, 5, 10, 15, np.inf],
    labels=[
        "Low",
        "Moderate",
        "High",
        "Very High"
    ]
)

print(df["InterestRateCategory"].value_counts())

# Create Financial Burden Feature

df["FinancialBurden"] = (
    df["DTIRatio"] * df["Income"]
)

print(df[["Income", "DTIRatio", "FinancialBurden"]].head())

# Check New Features 

new_features = [
    "LoanToIncomeRatio",
    "MonthlyLoanPayment",
    "DTIRiskCategory",
    "AgeGroup",
    "EmploymentExperience",
    "CreditRiskCategory",
    "InterestRateCategory",
    "FinancialBurden"
]

print(df[new_features].head())

# Check Missing Values

print(df[new_features].isnull().sum())

# Analyze Feature Relationship With Default

print(
    df.groupby("DTIRiskCategory", observed=True)["Default"]
    .mean()
    .mul(100)
    .sort_values(ascending=False)
)

# Save Feature-Engineered Dataset

os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/feature_engineered_loan_data.csv",
    index=False
)

print("Feature Engineering Completed!")
print("Final Dataset Shape:", df.shape)

