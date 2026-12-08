# Import dataset from first file
import pandas as pd 
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from Data_Collection import df

print("Dataset Shape:", df.shape)
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print(df.columns.tolist())


print(df.dtypes)


#Check Dataset Information

df.info()


#Check Missing Values

missing = df.isnull().sum()
print(missing[missing > 0])


#Missing Value Percentage
missing_percent = (df.isnull().sum() / len(df)) * 100
print(missing_percent[missing_percent > 0])


#Check Duplicate Records
print("Total Duplicates:", df.duplicated().sum())


# Check Unique Values
for col in df.columns:    print(f"{col}: {df[col].nunique()} unique values")


# Check Target Variable Distribution

print(df["Default"].value_counts())

print(    df["Default"]    .value_counts(normalize=True) * 100)


# Target Distribution Visualization

plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="Default")

plt.title("Loan Default Distribution")
plt.xlabel("Default (0 = No Default, 1 = Default)")
plt.ylabel("Number of Customers")

plt.show()


# Default Percentage Pie Chart

xyz = df["Default"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    xyz.values,
    labels=xyz.index,
    autopct="%1.2f%%",
    startangle=90
)

plt.title("Loan Default Percentage")

plt.show()



numeric_cols = df.select_dtypes(include=np.number).columns
print(numeric_cols.tolist())

quality_report = pd.DataFrame({    "Data_Type": df.dtypes,    "Missing_Values": df.isnull().sum(),    "Missing_Percentage": (df.isnull().sum() / len(df)) * 100,    "Unique_Values": df.nunique(),    "Duplicate_Count": df.duplicated().sum()})
print(quality_report)

quality_report.to_csv(    "reports/data_quality_report.csv")
print("Data Quality Report Saved Successfully!")