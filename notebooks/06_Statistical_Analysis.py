
# Import Libraries  &   Load Datasets
import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")
df = pd.read_csv(r"data\processed\cleaned_loan_data.csv")
print("Dataset Loaded Successfully!")


# Descriptive Statistics
# Calculate Mean

print(df.mean(numeric_only=True))


# Calculate Median

print(df.median(numeric_only=True))


# Calculate Mode

print(df.mode().iloc[0])


# Calculate Standard Deviation

print(df.std(numeric_only=True))


# Calculate Variance

print(df.var(numeric_only=True))


# Calculate Minimum and Maximum
print("Minimum Values:")
print(df.min(numeric_only=True))
print("Maximum Values:")
print(df.max(numeric_only=True))


# Generate Statistical Summary

print(df.describe().T)

# Distribution Analysis
# Calculate Skewness

numeric_cols = df.select_dtypes(include=np.number).columns
print(df[numeric_cols].skew())



# Calculate Kurtosis

print(df[numeric_cols].kurtosis())
# Correlation Analysis
# Pearson Correlation

pearson_corr = df[numeric_cols].corr(method="pearson")
print(pearson_corr)
# Spearman Correlation
spearman_corr = df[numeric_cols].corr(method="spearman")
print(spearman_corr)

# Correlation With Target Variable
target_corr = pearson_corr["Default"].sort_values(    ascending=False)
print(target_corr)

# Visualize Correlation

plt.figure(figsize=(13, 9))
sns.heatmap(    pearson_corr,    annot=True,    cmap="coolwarm",    fmt=".2f")
plt.title("Pearson Correlation Matrix")
plt.show()

# Hypothesis Testing
# Independent T-Test: Income vs Default
'''Hypotheses:
- H0: Mean income is equal between the two groups.
- H1: Mean income is different between the two groups
'''

group0 = df[df["Default"] == 0]["Income"]
group1 = df[df["Default"] == 1]["Income"]
t_stat, p_value = stats.ttest_ind(    group0,    group1,    equal_var=False)
print("T-Statistic:", t_stat)
print("P-Value:", p_value)
if p_value < 0.05:
    print("Reject Null Hypothesis")
else:    
    print("Fail to Reject Null Hypothesis")

# Mann-Whitney U Test: Loan Amount

group0 = df[df["Default"] == 0]["LoanAmount"]
group1 = df[df["Default"] == 1]["LoanAmount"]
statistic, p_value = stats.mannwhitneyu(    group0,    group1,    alternative="two-sided")
print("U Statistic:", statistic)
print("P-Value:", p_value)
# Chi-Square Test: Education vs Default

contingency_table = pd.crosstab(    df["Education"],    df["Default"])
chi2, p_value, dof, expected = stats.chi2_contingency(    contingency_table)
print("Chi-Square:", chi2)
print("P-Value:", p_value)
print("Degrees of Freedom:", dof)

# ANOVA Test: Income Across Loan Purposes

groups = [    group["Income"].values    for name, group in df.groupby("LoanPurpose")]
f_stat, p_value = stats.f_oneway(*groups)
print("F-Statistic:", f_stat)
print("P-Value:", p_value)

# Normality Testing
# Shapiro-Wilk Test


sample = df["Income"].dropna().sample(    n=5000,    random_state=42)
statistic, p_value = stats.shapiro(sample)
print("Shapiro Statistic:", statistic)
print("P-Value:", p_value)

# Q-Q Plot

plt.figure(figsize=(7, 5))
stats.probplot(    df["Income"].sample(2000, random_state=42),    dist="norm",    plot=plt)
plt.title("Income Normality Q-Q Plot")
plt.show()

# Statistical Comparison: Default vs Non-Default
# Compare Financial Characteristics

comparison = df.groupby("Default")[    ["Age", "Income", "LoanAmount",     "CreditScore", "InterestRate", "DTIRatio"]].agg(["mean", "median", "std"])
print(comparison)

