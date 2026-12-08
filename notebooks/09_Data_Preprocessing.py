import os
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

df = pd.read_csv(
    r"data\processed\feature_engineered_loan_data.csv"
)

print("Dataset Shape:", df.shape)
print(df.head())

# --------------------------------------------------
# 2. Separate Features and Target
# --------------------------------------------------

X = df.drop(columns=["Default", "LoanID"], errors="ignore")
y = df["Default"]

print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)

# Replace infinite values with NaN
X = X.replace([np.inf, -np.inf], np.nan)

# --------------------------------------------------
# 3. Identify Numerical and Categorical Columns
# --------------------------------------------------

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

print("\nNumerical Features:")
print(numeric_features)

print("\nCategorical Features:")
print(categorical_features)

# --------------------------------------------------
# 4. Train-Test Split
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# --------------------------------------------------
# 5. Numerical Data Preprocessing
# --------------------------------------------------

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]
)

# --------------------------------------------------
# 6. Categorical Data Preprocessing
# --------------------------------------------------

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]
)

# --------------------------------------------------
# 7. Combine Both Transformers
# --------------------------------------------------

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# --------------------------------------------------
# 8. Fit on Training Data and Transform Both Sets
# --------------------------------------------------

X_train_processed = preprocessor.fit_transform(X_train)

X_test_processed = preprocessor.transform(X_test)

# --------------------------------------------------
# 9. Final Results
# --------------------------------------------------

print("\nFinal Training Shape:", X_train_processed.shape)
print("Final Testing Shape:", X_test_processed.shape)

print("\nTraining Target Distribution:")
print(y_train.value_counts(normalize=True))

print("\nTesting Target Distribution:")
print(y_test.value_counts(normalize=True))

print("\nData Preprocessing Completed Successfully!")