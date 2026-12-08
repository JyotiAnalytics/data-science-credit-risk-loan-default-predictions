
# ==========================================================
# MODEL SAVING
# ==========================================================

import os
import joblib
import pandas as pd

# --------------------------------------------------
# 1. SET PROJECT PATH
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

REPORTS_DIR = os.path.join(
    BASE_DIR,
    "reports"
)

MODELS_DIR = os.path.join(
    BASE_DIR,
    "models"
)


# --------------------------------------------------
# 2. LOAD HYPERPARAMETER RESULTS
# --------------------------------------------------

results_path = os.path.join(
    REPORTS_DIR,
    "hyperparameter_tuning_results.csv"
)

if not os.path.exists(results_path):

    raise FileNotFoundError(
        "Hyperparameter results not found! "
        "Run 15_Hyperparameter_Tuning.py first."
    )

results_df = pd.read_csv(results_path)


# --------------------------------------------------
# 3. IDENTIFY BEST MODEL
# --------------------------------------------------

best_model_name = results_df.loc[
    results_df["Best ROC-AUC"].idxmax(),
    "Model"
]

print("Best Model:", best_model_name)


# --------------------------------------------------
# 4. LOAD TRAINED BEST MODEL
# --------------------------------------------------

# Load the model saved by the tuning script.
# IMPORTANT: Section 12 of the tuning script
# must have saved best_models[best_model_name].

tuning_model_path = os.path.join(
    MODELS_DIR,
    "credit_risk_model.joblib"
)

if not os.path.exists(tuning_model_path):

    raise FileNotFoundError(
        "Trained model not found! "
        "Run 15_Hyperparameter_Tuning.py first."
    )

best_model = joblib.load(tuning_model_path)


# --------------------------------------------------
# 5. SAVE BEST MODEL
# --------------------------------------------------

os.makedirs(
    MODELS_DIR,
    exist_ok=True
)

joblib.dump(
    best_model,
    os.path.join(
        MODELS_DIR,
        "credit_risk_model.joblib"
    )
)


# --------------------------------------------------
# 6. FINAL STATUS
# --------------------------------------------------

print("\nBest Model:", best_model_name)

print("\nBest ROC-AUC:",
      results_df["Best ROC-AUC"].max())

print("\nModel Saved Successfully!")

print("Model Path:", tuning_model_path)

print("\n" + "=" * 60)

print("MODEL SAVING COMPLETED SUCCESSFULLY!")

print("=" * 60)
