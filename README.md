

# 💳 Credit Risk & Loan Default Prediction

## 📌 Project Overview

The **Credit Risk & Loan Default Prediction** project uses Machine Learning to predict whether a loan applicant is likely to default on a loan.

The objective is to analyze customer financial information, identify important risk factors, and build a classification model that predicts loan default.

This project includes Data Analysis, SQL, Data Cleaning, Exploratory Data Analysis (EDA), Feature Engineering, Machine Learning, Model Evaluation, and Streamlit Deployment.

## 🎯 Project Objectives

- Analyze customer loan and financial information.
- Identify important factors associated with loan default.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Apply feature engineering techniques.
- Build and compare Machine Learning classification models.
- Evaluate model performance.
- Develop an interactive Streamlit application.

## 📂 Dataset Information

The dataset contains customer information and loan-related attributes.

### Dataset Features

| Feature | Description |
|---|---|
| LoanID | Unique loan identifier |
| Age | Customer age |
| Income | Customer annual income |
| LoanAmount | Loan amount |
| CreditScore | Customer credit score |
| MonthsEmployed | Employment duration |
| NumCreditLines | Number of credit lines |
| InterestRate | Loan interest rate |
| LoanTerm | Loan repayment term |
| DTIRatio | Debt-to-income ratio |
| Education | Education level |
| EmploymentType | Employment category |
| MaritalStatus | Marital status |
| HasMortgage | Mortgage information |
| HasDependents | Dependent information |
| LoanPurpose | Purpose of the loan |
| HasCoSigner | Co-signer information |
| Default | Target variable |

### Target Variable

- `0` – No Loan Default
- `1` – Loan Default

## 🛠️ Technologies Used

- Python
- SQL
- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Imbalanced-learn
- Joblib
- Streamlit
- Jupyter Notebook
- MySQL

## 📊 Project Workflow

1. Data Collection
2. Data Loading
3. Data Inspection
4. Data Cleaning
5. Exploratory Data Analysis (EDA)
6. Statistical Analysis
7. Outlier Detection
8. Feature Engineering
9. Data Preprocessing
10. Train-Test Split
11. Machine Learning Model Building
12. Model Comparison
13. Cross Validation
14. Hyperparameter Tuning
15. Model Evaluation
16. Model Saving
17. Streamlit Deployment
18. SQL Analysis

## 🤖 Machine Learning Algorithms

The following classification algorithms are considered:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

Additional algorithms can be included based on model performance.

## 📈 Model Evaluation Metrics

- Accuracy Score
- Precision Score
- Recall Score
- F1 Score
- Confusion Matrix
- Classification Report
- ROC-AUC Score
- Cross Validation Score

Because the dataset contains an imbalanced target variable, Precision, Recall, F1-score, and ROC-AUC are also considered during model evaluation.

## 🗂️ Project Structure

```text
Credit_Risk_Loan_Default_Prediction/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Loading.py
│   ├── 02_Data_Inspection.py
│   ├── 03_Data_Cleaning.py
│   ├── 04_EDA.py
│   ├── 05_Statistical_Analysis.py
│   ├── 06_Outlier_Detection.py
│   ├── 07_Feature_Engineering.py
│   ├── 08_Data_Preprocessing.py
│   ├── 09_Train_Test_Split.py
│   ├── 10_Logistic_Regression.py
│   ├── 11_Decision_Tree.py
│   ├── 12_Random_Forest.py
│   ├── 13_Model_Comparison.py
│   ├── 14_Cross_Validation.py
│   ├── 15_Hyperparameter_Tuning.py
│   └── 16_Model_Saving.py
│
├── sql/
│   ├── 01_Create_Database.sql
│   ├── 02_Data_Exploration.sql
│   ├── 03_Data_Cleaning.sql
│   ├── 04_Data_Analysis.sql
│   └── 05_Business_Insights.sql
│
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   └── model_evaluation.py
│
├── models/
│   └── credit_risk_model.joblib
│
├── visualizations/
│
├── reports/
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Credit_Risk_Loan_Default_Prediction
```

### 3. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

## 🌐 Streamlit Application

The Streamlit application allows users to enter customer and loan-related information and receive a model prediction.

Application features:

- Customer information input
- Loan information input
- Credit risk prediction
- Default probability (if supported by the saved model)
- Interactive user interface

## 📌 Key Learning Outcomes

- Practical experience with Python for Data Science.
- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- SQL queries for data analysis.
- Feature engineering.
- Machine Learning classification.
- Model evaluation and comparison.
- Model deployment using Streamlit.
- Git and GitHub project management.

## 👨‍💻 Author

Jyoti Ranjan Bhanja

Data Science | Python | SQL | Machine Learning

## ⚠️ Disclaimer

This project is developed for educational and learning purposes. Its predictions are not intended to be used as the sole basis for real-world lending or financial decisions.
