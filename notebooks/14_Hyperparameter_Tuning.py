
import os
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    GridSearchCV,
    RandomizedSearchCV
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



# 1. LOAD DATASET


df = pd.read_csv(
    r"data\processed\feature_engineered_loan_data.csv"
)

print("Dataset Shape:", df.shape)

# 2. SEPARATE FEATURES AND TARGET


X = df.drop(
    columns=["Default", "LoanID"],
    errors="ignore"
)

y = df["Default"]

X = X.replace([np.inf, -np.inf], np.nan)



# 3. IDENTIFY NUMERIC AND CATEGORICAL FEATURES

numeric_features = X.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

print("Numeric Features:", len(numeric_features))
print("Categorical Features:", len(categorical_features))



# 4. TRAIN TEST SPLIT

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training Shape:", X_train.shape)
print("Testing Shape:", X_test.shape)



# 5. DATA PREPROCESSING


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



# 6. STRATIFIED CROSS VALIDATION


cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)



# 7. DEFINE MODELS AND PARAMETERS


models = {

    # LOGISTIC REGRESSION

    "Logistic Regression": (

        LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ),

        {
            "model__C": [0.1, 1, 10],
            "model__solver": ["lbfgs"]
        }
    ),


    # DECISION TREE

    "Decision Tree": (

        DecisionTreeClassifier(
            random_state=42,
            class_weight="balanced"
        ),

        {
            "model__max_depth": [5, 10, 15],
            "model__min_samples_split": [2, 10],
            "model__min_samples_leaf": [2, 5]
        }
    ),


    # RANDOM FOREST - OPTIMIZED

    "Random Forest": (

        RandomForestClassifier(
            random_state=42,
            class_weight="balanced",
            n_jobs=1
        ),

        {
            "model__n_estimators": [50, 100],
            "model__max_depth": [8, 12, None],
            "model__min_samples_split": [2, 10],
            "model__min_samples_leaf": [2, 5]
        }
    ),


    # GRADIENT BOOSTING

    "Gradient Boosting": (

        GradientBoostingClassifier(
            random_state=42
        ),

        {
            "model__n_estimators": [50, 100],
            "model__learning_rate": [0.05, 0.1],
            "model__max_depth": [2, 3]
        }
    )

}


# 8. HYPERPARAMETER TUNING


results = []

best_models = {}

for name, (model, parameters) in models.items():

    print("\n" + "=" * 60)
    print("OPTIMIZING:", name)
    print("=" * 60)

    pipeline = Pipeline([

        ("preprocessor", preprocessor),

        ("model", model)

    ])


    # RANDOM FOREST RANDOMIZED SEARCH

    if name == "Random Forest":

        search = RandomizedSearchCV(

            estimator=pipeline,

            param_distributions=parameters,

            n_iter=6,

            scoring="roc_auc",

            cv=cv,

            random_state=42,

            n_jobs=-1,

            verbose=1

        )


    # OTHER MODELS GRID SEARCH

    else:

        search = GridSearchCV(

            estimator=pipeline,

            param_grid=parameters,

            scoring="roc_auc",

            cv=cv,

            n_jobs=-1,

            verbose=1

        )


    # TRAIN MODEL

    search.fit(X_train, y_train)


    # SAVE BEST MODEL

    best_models[name] = search.best_estimator_


    # STORE RESULTS

    results.append({

        "Model": name,

        "Best ROC-AUC": search.best_score_,

        "Best Parameters": search.best_params_

    })


    print("\nBest ROC-AUC:", search.best_score_)

    print("Best Parameters:", search.best_params_)



# 9. COMPARE OPTIMIZED MODELS


results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Best ROC-AUC",
    ascending=False
)

print("\n" + "=" * 60)

print("HYPERPARAMETER TUNING RESULTS")

print("=" * 60)

print(results_df.to_string(index=False))



# 10. SAVE RESULTS


os.makedirs("reports", exist_ok=True)

results_df.to_csv(

    "reports/hyperparameter_tuning_results.csv",

    index=False

)

print("\nResults saved successfully!")


# ==========================================================
# 11. FIND BEST PERFORMING MODEL
# ==========================================================

best_model_name = results_df.iloc[0]["Model"]

best_model = best_models[best_model_name]

print("\nBest Model:", best_model_name)


# ==========================================================
# 12. SAVE BEST MODEL
# ==========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODELS_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(MODELS_DIR, exist_ok=True)

model_path = os.path.join(
    MODELS_DIR,
    "credit_risk_model.joblib"
)

joblib.dump(best_model, model_path)

print("\nBest Model Saved Successfully!")

print("Model Path:", model_path)

# ==========================================================
# 13. FINAL STATUS
# ==========================================================

print("\n" + "=" * 60)

print("HYPERPARAMETER TUNING COMPLETED SUCCESSFULLY!")

print("=" * 60)