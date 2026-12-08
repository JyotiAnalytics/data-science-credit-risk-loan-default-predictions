import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance

# --------------------------------------------------
# 1. Create Output Folders
# --------------------------------------------------

os.makedirs("visualizations/feature_importance", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# --------------------------------------------------
# 2. Load Dataset
# --------------------------------------------------

df =pd.read_csv(r"data\processed\feature_engineered_loan_data.csv")


print("Dataset Shape:", df.shape)

# --------------------------------------------------
# 3. Separate Features and Target
# --------------------------------------------------

X = df.drop(columns=["Default", "LoanID"], errors="ignore")
y = df["Default"]

X = X.replace([np.inf, -np.inf], np.nan)

# --------------------------------------------------
# 4. Identify Numerical and Categorical Features
# --------------------------------------------------

numeric_features = X.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# --------------------------------------------------
# 5. Train-Test Split
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# --------------------------------------------------
# 6. Preprocessing
# --------------------------------------------------

numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# --------------------------------------------------
# 7. Create Random Forest Pipeline
# --------------------------------------------------

model = Pipeline([
    ("preprocessor", preprocessor),

    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    ))
])

# --------------------------------------------------
# 8. Train Model
# --------------------------------------------------

model.fit(X_train, y_train)

print("\nRandom Forest Model Trained!")

# --------------------------------------------------
# 9. Random Forest Feature Importance
# --------------------------------------------------

trained_rf = model.named_steps["classifier"]

feature_names = (
    model.named_steps["preprocessor"]
    .get_feature_names_out()
)

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": trained_rf.feature_importances_
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nRANDOM FOREST FEATURE IMPORTANCE")
print(importance_df.head(20))

# --------------------------------------------------
# 10. Visualize Random Forest Importance
# --------------------------------------------------

plt.figure(figsize=(12, 8))

sns.barplot(
    data=importance_df.head(15),
    x="Importance",
    y="Feature"
)

plt.title("Top 15 Random Forest Feature Importance")
plt.tight_layout()

plt.savefig(
    "visualizations/feature_importance/random_forest_importance.png"
)

plt.close()

# --------------------------------------------------
# 11. Permutation Feature Importance
# --------------------------------------------------

permutation = permutation_importance(
    model,
    X_test,
    y_test,
    scoring="roc_auc",
    n_repeats=5,
    random_state=42,
    n_jobs=-1
)

permutation_df = pd.DataFrame({
    "Feature": X_test.columns,
    "Importance": permutation.importances_mean,
    "Std": permutation.importances_std
})

permutation_df = permutation_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nPERMUTATION FEATURE IMPORTANCE")
print(permutation_df.head(20))

# --------------------------------------------------
# 12. Visualize Permutation Importance
# --------------------------------------------------

plt.figure(figsize=(12, 8))

sns.barplot(
    data=permutation_df.head(15),
    x="Importance",
    y="Feature"
)

plt.title("Top 15 Permutation Feature Importance")
plt.tight_layout()

plt.savefig(
    "visualizations/feature_importance/permutation_importance.png"
)

plt.close()

# --------------------------------------------------
# 13. Save Results
# --------------------------------------------------

importance_df.to_csv(
    "reports/random_forest_feature_importance.csv",
    index=False
)

permutation_df.to_csv(
    "reports/permutation_feature_importance.csv",
    index=False
)

print("\nFeature Importance Analysis Completed!")


import shap

# Transform test data
X_test_transformed = (
    model.named_steps["preprocessor"]
    .transform(X_test)
)

# Explain Random Forest predictions
explainer = shap.TreeExplainer(
    model.named_steps["classifier"]
)

shap_values = explainer.shap_values(
    X_test_transformed
)

# Summary visualization
shap.summary_plot(
    shap_values,
    X_test_transformed,
    feature_names=feature_names
)