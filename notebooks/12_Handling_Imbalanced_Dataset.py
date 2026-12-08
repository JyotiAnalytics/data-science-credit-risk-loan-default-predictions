import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler
from imblearn.over_sampling import RandomOverSampler
from imblearn.pipeline import Pipeline as ImbPipeline

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    recall_score,
    precision_score,
    f1_score,
    roc_auc_score
)

# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

df = pd.read_csv(
    r"data\processed\feature_engineered_loan_data.csv"
)

# --------------------------------------------------
# 2. Separate Features and Target
# --------------------------------------------------

X = df.drop(columns=["Default", "LoanID"], errors="ignore")
y = df["Default"]

X = X.replace([np.inf, -np.inf], np.nan)

# --------------------------------------------------
# 3. Identify Features
# --------------------------------------------------

numeric_features = X.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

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

# --------------------------------------------------
# 5. Preprocessing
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
# 6. Define Balancing Techniques
# --------------------------------------------------

samplers = {
    "Original Data": "passthrough",
    "Random Over Sampling": RandomOverSampler(
        random_state=42
    ),
    "Random Under Sampling": RandomUnderSampler(
        random_state=42
    ),
    "SMOTE": SMOTE(random_state=42)
}

results = []

# --------------------------------------------------
# 7. Train and Compare
# --------------------------------------------------

for name, sampler in samplers.items():

    pipeline = ImbPipeline([
        ("preprocessor", preprocessor),
        ("sampler", sampler),
        ("model", LogisticRegression(max_iter=1000))
    ])

    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    y_prob = pipeline.predict_proba(X_test)[:, 1]

    results.append({
        "Technique": name,
        "Precision": precision_score(
            y_test, y_pred, zero_division=0
        ),
        "Recall": recall_score(
            y_test, y_pred, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, y_pred, zero_division=0
        ),
        "ROC-AUC": roc_auc_score(y_test, y_prob)
    })

    print("\nTechnique:", name)
    print(classification_report(y_test, y_pred))

# --------------------------------------------------
# 8. Compare Results
# --------------------------------------------------

results_df = pd.DataFrame(results)

print("\nBALANCING TECHNIQUE COMPARISON")
print(results_df)

# --------------------------------------------------
# 9. Visualize Results
# --------------------------------------------------

results_df.set_index("Technique")[
    ["Precision", "Recall", "F1 Score", "ROC-AUC"]
].plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Imbalanced Dataset Technique Comparison")
plt.ylabel("Score")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(
    "visualizations/imbalance_comparison.png"
)

plt.show()

# --------------------------------------------------
# 10. Check Original and Balanced Distribution
# --------------------------------------------------

print("\nOriginal Training Distribution:")
print(y_train.value_counts())

print("\nSMOTE Training Distribution:")

X_train_processed = preprocessor.fit_transform(X_train)

X_train_smote, y_train_smote = SMOTE(
    random_state=42
).fit_resample(X_train_processed, y_train)

print(y_train_smote.value_counts())

print("\nImbalanced Dataset Analysis Completed!")