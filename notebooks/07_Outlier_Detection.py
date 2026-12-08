# Import Libraries & Load Dataset

import os
import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv(r"data\processed\cleaned_loan_data.csv")

print("Dataset Loaded Successfully!")
print("Shape:", df.shape)

# Select Numerical Columns

numeric_cols = df.select_dtypes(include=np.number).columns

numeric_cols = numeric_cols.drop("Default")

print(numeric_cols.tolist())


# Detect Outliers Using IQR
'''
IQR = Q3 - Q1

Lower Limit = Q1 - 1.5 × IQR

Upper Limit = Q3 + 1.5 × IQR'''

outlier_report = []

for col in numeric_cols:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    count = ((df[col] < lower) | (df[col] > upper)).sum()

    percentage = (count / len(df)) * 100

    outlier_report.append({
        "Column": col,
        "Lower_Bound": lower,
        "Upper_Bound": upper,
        "Outlier_Count": count,
        "Outlier_Percentage": percentage
    })

outlier_df = pd.DataFrame(outlier_report)

print(outlier_df)


# Visualize Outliers Using Boxplots

for col in numeric_cols:

    plt.figure(figsize=(8, 4))

    sns.boxplot(x=df[col])

    plt.title(f"Outlier Detection - {col}")

    plt.show()


# Detect Outliers Using Z-Score
 
from scipy.stats import zscore
for col in numeric_cols:
    z_scores = np.abs(zscore(df[col]))    
    count = (z_scores > 3).sum()    
    print(f"{col}: {count} Outliers")


# Calculate Outlier Percentage
outlier_percentage = (    outlier_df[["Column", "Outlier_Percentage"]])
print(outlier_percentage)


# Visualize Outlier Counts
plt.figure(figsize=(12, 6))
sns.barplot(    data=outlier_df,    x="Column",    y="Outlier_Count")
plt.title("Outlier Count by Numerical Features")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Outlier Treatment Using Capping

df_capped = df.copy()
for col in numeric_cols:   
    Q1 = df_capped[col].quantile(0.25)
    Q3 = df_capped[col].quantile(0.75)   
    IQR = Q3 - Q1    
    lower = Q1 - 1.5 * IQR    
    upper = Q3 + 1.5 * IQR    
    df_capped[col] = df_capped[col].clip(        lower=lower,        upper=upper    )
print("Outlier Capping Completed!")


# Compare Before and After

comparison = pd.DataFrame({    "Original_Mean": df[numeric_cols].mean(),    "Capped_Mean": df_capped[numeric_cols].mean(),    "Original_Std": df[numeric_cols].std(),    "Capped_Std": df_capped[numeric_cols].std()})
print(comparison)


# Save Outlier-Treated Dataset

os.makedirs("data/processed", exist_ok=True)
df_capped.to_csv(    "data/processed/outlier_treated_loan_data.csv",    index=False)
print("Outlier Treated Dataset Saved Successfully!")
print("Final Shape:", df_capped.shape)


 