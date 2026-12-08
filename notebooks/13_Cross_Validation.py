import os
import numpy as np
import pandas as pd

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier
)

# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

df = pd.read_csv(
    r"data\processed\feature_engineered_loan_data.csv"
)

print("Dataset Shape:", df.shape)

# --------------------------------------------------
# 2. Separate Features and Target
# --------------------------------------------------

X = df.drop(columns=["Default", "LoanID"], errors="ignore")
y = df["Default"]

X = X.replace([np.inf, -np.inf], np.nan)

# --------------------------------------------------
# 3. Identify Numerical and Categorical Features
# --------------------------------------------------

numeric_features = X.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# --------------------------------------------------
# 4. Preprocessing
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
# 5. Define Models
# --------------------------------------------------

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42,
        class_weight="balanced"
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        random_state=42
    )
}

# --------------------------------------------------
# 6. Stratified K-Fold
# --------------------------------------------------

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# --------------------------------------------------
# 7. Define Evaluation Metrics
# --------------------------------------------------

scoring = {
    "accuracy": "accuracy",
    "precision": "precision",
    "recall": "recall",
    "f1": "f1",
    "roc_auc": "roc_auc"
}

# --------------------------------------------------
# 8. Cross-Validation
# --------------------------------------------------

results = []

for name, model in models.items():

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    scores = cross_validate(
        pipeline,
        X,
        y,
        cv=cv,
        scoring=scoring,
        n_jobs=-1
    )

    results.append({
        "Model": name,
        "Accuracy": scores["test_accuracy"].mean(),
        "Precision": scores["test_precision"].mean(),
        "Recall": scores["test_recall"].mean(),
        "F1 Score": scores["test_f1"].mean(),
        "ROC-AUC": scores["test_roc_auc"].mean()
    })

    print("\nModel:", name)

    print(
        "Mean Accuracy:",
        scores["test_accuracy"].mean()
    )

    print(
        "Mean Precision:",
        scores["test_precision"].mean()
    )

    print(
        "Mean Recall:",
        scores["test_recall"].mean()
    )

    print(
        "Mean F1 Score:",
        scores["test_f1"].mean()
    )

    print(
        "Mean ROC-AUC:",
        scores["test_roc_auc"].mean()
    )

# --------------------------------------------------
# 9. Compare Models
# --------------------------------------------------

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="ROC-AUC",
    ascending=False
)

print("\nCROSS-VALIDATION RESULTS")
print(results_df)

# --------------------------------------------------
# 10. Save Results
# --------------------------------------------------

os.makedirs("reports", exist_ok=True)

results_df.to_csv(
    "reports/cross_validation_results.csv",
    index=False
)

print("\nCross-Validation Completed Successfully!")
