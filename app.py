
import numpy as np
import pandas as pd
import streamlit as st
import joblib

from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Credit Risk Prediction",
    page_icon="🏦",
    layout="wide"
)

# ==========================================
# 2. LOAD TRAINED MODEL
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "credit_risk_model.joblib"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()

except FileNotFoundError:
    st.error("Model file not found inside models folder!")
    st.stop()

except Exception as e:
    st.error(f"Model Loading Error: {e}")
    st.stop()


# ==========================================
# 3. APPLICATION TITLE
# ==========================================

st.title("🏦 Credit Risk & Loan Default Prediction")

st.write(
    "Machine Learning Based Loan Default Prediction System"
)

st.divider()


# ==========================================
# 4. USER INPUT
# ==========================================

st.subheader("👤 Applicant Information")

col1, col2, col3 = st.columns(3)


with col1:

    Age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=30
    )

    Income = st.number_input(
        "Annual Income",
        min_value=0,
        value=50000
    )

    LoanAmount = st.number_input(
        "Loan Amount",
        min_value=0,
        value=10000
    )

    CreditScore = st.number_input(
        "Credit Score",
        min_value=0,
        max_value=1000,
        value=700
    )

    MonthsEmployed = st.number_input(
        "Months Employed",
        min_value=0,
        value=36
    )


with col2:

    NumCreditLines = st.number_input(
        "Number of Credit Lines",
        min_value=0,
        value=2
    )

    InterestRate = st.number_input(
        "Interest Rate",
        min_value=0.0,
        value=10.0
    )

    LoanTerm = st.number_input(
        "Loan Term (Months)",
        min_value=1,
        value=12
    )

    DTIRatio = st.number_input(
        "DTI Ratio",
        min_value=0.0,
        value=0.3
    )

    Education = st.selectbox(
        "Education",
        ["High School", "Bachelor's", "Master's", "PhD"]
    )


with col3:

    EmploymentType = st.selectbox(
        "Employment Type",
        ["Full-time", "Part-time", "Self-employed", "Unemployed"]
    )

    MaritalStatus = st.selectbox(
        "Marital Status",
        ["Single", "Married", "Divorced"]
    )

    HasMortgage = st.selectbox(
        "Has Mortgage",
        ["Yes", "No"]
    )

    HasDependents = st.selectbox(
        "Has Dependents",
        ["Yes", "No"]
    )

    LoanPurpose = st.selectbox(
        "Loan Purpose",
        ["Home", "Auto", "Education", "Business", "Other"]
    )

    HasCoSigner = st.selectbox(
        "Has Co-Signer",
        ["Yes", "No"]
    )


st.divider()


# ==========================================
# 5. PREDICTION
# ==========================================

if st.button(
    "🔍 Predict Loan Default Risk",
    use_container_width=True
):

    if Income <= 0:
        st.error("Income must be greater than zero.")

    else:

        try:

            # ------------------------------
            # CREATE INPUT DATAFRAME
            # ------------------------------

            input_data = pd.DataFrame({

                "Age": [Age],
                "Income": [Income],
                "LoanAmount": [LoanAmount],
                "CreditScore": [CreditScore],
                "MonthsEmployed": [MonthsEmployed],
                "NumCreditLines": [NumCreditLines],
                "InterestRate": [InterestRate],
                "LoanTerm": [LoanTerm],
                "DTIRatio": [DTIRatio],
                "Education": [Education],
                "EmploymentType": [EmploymentType],
                "MaritalStatus": [MaritalStatus],
                "HasMortgage": [HasMortgage],
                "HasDependents": [HasDependents],
                "LoanPurpose": [LoanPurpose],
                "HasCoSigner": [HasCoSigner]

            })


            # ------------------------------
            # FEATURE ENGINEERING
            # ------------------------------

            input_data["LoanToIncomeRatio"] = (
                input_data["LoanAmount"] /
                input_data["Income"]
            )

            input_data["MonthlyLoanPayment"] = (
                input_data["LoanAmount"] /
                input_data["LoanTerm"]
            )

            input_data["DTIRiskCategory"] = pd.cut(
                input_data["DTIRatio"],
                bins=[-np.inf, 0.2, 0.4, 0.6, np.inf],
                labels=["Low", "Medium", "High", "Very High"]
            )

            input_data["AgeGroup"] = pd.cut(
                input_data["Age"],
                bins=[0, 25, 35, 50, 100],
                labels=["Young", "Adult", "Middle Age", "Senior"]
            )

            input_data["EmploymentExperience"] = pd.cut(
                input_data["MonthsEmployed"],
                bins=[-1, 12, 60, 120, np.inf],
                labels=["Low", "Medium", "High", "Very High"]
            )

            input_data["CreditRiskCategory"] = pd.cut(
                input_data["CreditScore"],
                bins=[-1, 580, 670, 740, 850, np.inf],
                labels=[
                    "Poor",
                    "Fair",
                    "Good",
                    "Very Good",
                    "Excellent"
                ]
            )

            input_data["InterestRateCategory"] = pd.cut(
                input_data["InterestRate"],
                bins=[-np.inf, 5, 10, 15, np.inf],
                labels=["Low", "Medium", "High", "Very High"]
            )

            input_data["FinancialBurden"] = (
                input_data["DTIRatio"] *
                input_data["Income"]
            )


            # ------------------------------
            # MODEL PREDICTION
            # ------------------------------

            prediction = model.predict(input_data)[0]

            st.subheader("📊 Prediction Result")

            if prediction == 1:

                st.error("⚠️ Higher Loan Default Risk")

            else:

                st.success("✅ Lower Loan Default Risk")


            # ------------------------------
            # PREDICTION PROBABILITY
            # ------------------------------

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(input_data)[0]

                classes = list(model.classes_)

                if 1 in classes:

                    default_index = classes.index(1)

                    default_probability = (
                        probabilities[default_index] * 100
                    )

                    st.metric(
                        "Predicted Default Probability",
                        f"{default_probability:.2f}%"
                    )

                    st.progress(
                        float(default_probability / 100)
                    )


        except Exception as e:

            st.error(f"Prediction Error: {e}")


# ==========================================
# 6. FOOTER
# ==========================================

st.divider()

st.caption(
    "Credit Risk Prediction | Machine Learning Project | "
    "Educational use only. Not a real lending decision system."
)
