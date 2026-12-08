# 1. Import Required Libraries

import os
import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

print("Libraries imported successfully!")


# 2. Create Project Directories

folders = [
    "data/raw",
    "data/processed",
    "notebooks",
    "sql",
    "src",
    "models",
    "visualizations",
    "reports"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

print("All project folders created successfully!")


# 3. Load Dataset

df = pd.read_csv(r"data\Loan_default.csv")

print(df.head())

# 4. Dataset Shape

print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

# 5. Display Column Names

print(df.columns.tolist())

# 6. Dataset Information

df.info()

# 7. Statistical Summary

print(df.describe())

# 8. First 5 Rows

print(df.head())

# 9. Last 5 Rows

print(df.tail())

# 10. Random 5 Rows

print(df.sample(5))
