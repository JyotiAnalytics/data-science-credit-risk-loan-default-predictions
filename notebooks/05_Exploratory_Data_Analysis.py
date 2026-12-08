# Import Libraries and Load Dataset
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")
df = pd.read_csv("data/processed/cleaned_loan_data.csv")
print("Dataset Loaded Successfully!")
print(df.shape)


# Univariate Analysis


# Age Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Age"], bins=30, kde=True)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()


# Income Distribution
plt.figure(figsize=(8, 5))

sns.histplot(df["Income"], bins=30, kde=True)
plt.title("Income Distribution")
plt.show()


# Loan Amount Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["LoanAmount"], bins=30, kde=True)
plt.title("Loan Amount Distribution")
plt.show()


# Credit Score Distribution
plt.figure(figsize=(8, 5)) 

sns.histplot(df["CreditScore"], bins=30, kde=True)
plt.title("Credit Score Distribution")
plt.show()


# Categorical Analysis
# Education Distribution

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Education")
plt.title("Education Distribution")
plt.xticks(rotation=30)
plt.show()


# Employment Type Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="EmploymentType")
plt.title("Employment Type Distribution")
plt.xticks(rotation=30)
plt.show()


# Loan Purpose Distribution
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="LoanPurpose")
plt.title("Loan Purpose Distribution")
plt.xticks(rotation=30)
plt.show()


# Bivariate Analysis

# Age vs Default

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Default", y="Age")
plt.title("Age vs Loan Default")
plt.show()


# Income vs Default

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Default", y="Income")
plt.title("Income vs Loan Default")
plt.show()


# Credit Score vs Default

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Default", y="CreditScore")
plt.title("Credit Score vs Loan Default")
plt.show()


# Loan Amount vs Default

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Default", y="LoanAmount")
plt.title("Loan Amount vs Default")
plt.show()


# Categorical vs Default

# Education vs Default

plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="Education", hue="Default")
plt.title("Education vs Loan Default")
plt.xticks(rotation=30)
plt.show()


# Employment Type vs Default

plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="EmploymentType", hue="Default")
plt.title("Employment Type vs Loan Default")
plt.show()


# Loan Purpose vs Default

plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="LoanPurpose", hue="Default")
plt.title("Loan Purpose vs Loan Default")
plt.xticks(rotation=30)
plt.show()


# Multivariate Analysis

# Correlation Matrix

numeric_df = df.select_dtypes(include=np.number)
correlation = numeric_df.corr()
plt.figure(figsize=(13, 9))
sns.heatmap(    correlation,    annot=True,    cmap="coolwarm",    fmt=".2f")
plt.title("Credit Risk Correlation Heatmap")
plt.show()


# Default Rate Analysis
# Default Rate by Education

education_default = df.groupby("Education")["Default"].mean() * 100
print(education_default.sort_values(ascending=False))


# Default Rate by Employment Type

employment_default = df.groupby("EmploymentType")["Default"].mean() * 100
print(employment_default.sort_values(ascending=False))


# Default Rate by Loan Purpose

purpose_default = df.groupby("LoanPurpose")["Default"].mean() * 100
print(purpose_default.sort_values(ascending=False))


# Save EDA Visualizations
os.makedirs("visualizations", exist_ok=True)
plt.figure(figsize=(8, 5))
sns.histplot(df["CreditScore"], bins=30, kde=True)
plt.title("Credit Score Distribution")
plt.savefig(    "visualizations/credit_score_distribution.png",    dpi=300,    bbox_inches="tight")
plt.close()
print("EDA Visualization Saved Successfully!")


