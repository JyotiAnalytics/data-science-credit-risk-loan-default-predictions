# 💳 CREDIT RISK & LOAN DEFAULT PREDICTION

### An End-to-End Data Science and Machine Learning Project

**A comprehensive machine learning project focused on analyzing borrower financial information, identifying credit risk patterns, and predicting the possibility of loan default using Python, SQL, Machine Learning, and Streamlit.**

---

## 📌 1. PROJECT OVERVIEW

Credit risk is one of the most important challenges faced by financial institutions. Lending money to borrowers involves uncertainty because some borrowers may fail to repay their loans on time.

The **Credit Risk & Loan Default Prediction** project uses Data Science and Machine Learning techniques to analyze historical loan information and identify patterns associated with loan default.

This project follows an end-to-end Data Science workflow, starting from raw dataset exploration and data cleaning to feature engineering, exploratory data analysis, statistical analysis, SQL querying, machine learning model development, model evaluation, and application development using Streamlit.

The primary objective is to develop a classification model that predicts whether a borrower is likely to default on a loan based on financial, demographic, and credit-related information.

### 🎯 Main Objective

To analyze loan applicant information and build a machine learning classification system that predicts loan default risk using historical loan data.

---

## 🎯 2. PROJECT OBJECTIVES

The major objectives of this project are:

- Understand the structure and characteristics of loan-related datasets.
- Perform data cleaning and preprocessing.
- Identify missing values, duplicate records, and inconsistent data.
- Conduct Exploratory Data Analysis (EDA).
- Analyze relationships between borrower characteristics and loan default.
- Perform statistical analysis and correlation analysis.
- Apply feature engineering techniques.
- Identify and handle outliers.
- Perform SQL-based data analysis.
- Build multiple machine learning classification models.
- Compare machine learning model performance.
- Apply cross-validation techniques.
- Perform hyperparameter tuning.
- Identify important features influencing model predictions.
- Save the trained machine learning model.
- Develop an interactive Streamlit application.

---

## 📂 3. DATASET INFORMATION

The project uses a loan default dataset containing borrower demographic, financial, employment, and loan-related information.

**Dataset File:** `Loan_default.csv`

### Dataset Features

| Feature | Description |
|---|---|
| LoanID | Unique loan identification number |
| Age | Age of the borrower |
| Income | Annual income of the borrower |
| LoanAmount | Total loan amount |
| CreditScore | Borrower's credit score |
| MonthsEmployed | Number of months employed |
| NumCreditLines | Number of existing credit lines |
| InterestRate | Loan interest rate |
| LoanTerm | Loan repayment term |
| DTIRatio | Debt-to-Income ratio |
| Education | Borrower's education level |
| EmploymentType | Type of employment |
| MaritalStatus | Marital status |
| HasMortgage | Indicates whether the borrower has a mortgage |
| HasDependents | Indicates whether the borrower has dependents |
| LoanPurpose | Purpose of the loan |
| HasCoSigner | Indicates whether the loan has a co-signer |
| Default | Target variable indicating loan default |

### 🎯 Target Variable

**Default**

- `0` – No Loan Default
- `1` – Loan Default

The target variable is used to train classification models.

---

## 🛠️ 4. TECHNOLOGIES AND TOOLS USED

The following technologies and libraries are used throughout the project.

### Programming Language
- Python

### Data Manipulation
- NumPy
- Pandas

### Data Visualization
- Matplotlib
- Seaborn

### Statistical Analysis
- SciPy
- NumPy
- Pandas

### Machine Learning
- Scikit-learn

### Model Persistence
- Joblib

### Database
- SQL

### Application Development
- Streamlit

### Development Environment
- Visual Studio Code
- Jupyter Notebook
- Git
- GitHub

### Version Control
- Git
- GitHub
- Git LFS

---

## 🔄 5. PROJECT WORKFLOW

This project follows a structured Data Science workflow.

1. Data Collection
2. Data Loading
3. Data Understanding
4. Data Inspection
5. Data Cleaning
6. Data Preprocessing
7. Exploratory Data Analysis
8. Statistical Analysis
9. Data Visualization
10. Outlier Detection and Treatment
11. Feature Engineering
12. Feature Selection
13. SQL Analysis
14. Machine Learning Model Development
15. Model Comparison
16. Cross-Validation
17. Hyperparameter Tuning
18. Model Evaluation
19. Feature Importance Analysis
20. Model Saving
21. Streamlit Application Development

---

## 🧹 6. DATA CLEANING AND PREPROCESSING

Data cleaning is an important step in preparing raw loan data for analysis and machine learning.

The following operations are performed:

- Dataset loading using Pandas.
- Dataset shape and structure inspection.
- Column name inspection.
- Data type verification.
- Missing value identification.
- Duplicate record detection.
- Data consistency checking.
- Data quality analysis.
- Unnecessary column identification.
- Data preprocessing.
- Cleaned dataset generation.

**Output:** Cleaned loan dataset saved inside the `data/processed/` directory.

---

## 📊 7. EXPLORATORY DATA ANALYSIS (EDA)

Exploratory Data Analysis is performed to understand the dataset and discover meaningful patterns.

### Univariate Analysis

- Age distribution.
- Income distribution.
- Loan amount distribution.
- Credit score distribution.
- Interest rate distribution.
- Employment duration distribution.
- Loan default distribution.

### Bivariate Analysis

- Age vs Default.
- Income vs Default.
- Loan Amount vs Default.
- Credit Score vs Default.
- Interest Rate vs Default.
- Employment Duration vs Default.
- Debt-to-Income Ratio vs Default.
- Loan Term vs Default.

### Multivariate Analysis

- Correlation analysis.
- Feature relationship analysis.
- Financial characteristics comparison.
- Borrower profile analysis.
- Default pattern identification.

### Data Visualization Techniques

- Histogram
- Bar Chart
- Count Plot
- Box Plot
- Violin Plot
- Scatter Plot
- Pair Plot
- Heatmap
- Pie Chart

**Objective:** Understand how financial and demographic variables relate to loan default.

---

## 📐 8. STATISTICAL ANALYSIS

Statistical techniques are used to understand the distribution and relationships within the dataset.

Analysis includes:

- Descriptive statistics.
- Mean, median, and mode.
- Variance and standard deviation.
- Quartiles and percentiles.
- Skewness and kurtosis.
- Correlation analysis.
- Distribution analysis.
- Outlier analysis.

These techniques help identify important patterns and understand the statistical characteristics of borrower information.

---

## ⚙️ 9. FEATURE ENGINEERING

Feature engineering transforms existing variables into meaningful features that may improve machine learning performance.

The project includes engineered features such as:

| Feature | Description |
|---|---|
| LoanToIncomeRatio | Loan amount relative to borrower income |
| MonthlyLoanPayment | Estimated monthly loan payment |
| DTIRiskCategory | Categorized debt-to-income risk |
| AgeGroup | Borrower age categories |
| EmploymentExperience | Employment experience categories |
| CreditRiskCategory | Credit score-based risk categories |
| InterestRateCategory | Interest rate categories |
| FinancialBurden | Financial burden indicator |

These features provide additional information about borrower financial conditions.

**Note:** The feature engineering transformations used during model training must also be applied consistently during prediction.

---

## 📉 10. OUTLIER DETECTION AND TREATMENT

Outliers are extreme observations that differ significantly from other values in a dataset.

The project includes:

- Interquartile Range (IQR) analysis.
- Box plot visualization.
- Outlier identification.
- Numerical feature analysis.
- Outlier treatment.
- Processed dataset generation.

The objective is to understand extreme financial values and prepare suitable data for further analysis.

---

## 🗄️ 11. SQL DATA ANALYSIS

SQL is used to perform structured data analysis and retrieve meaningful information from loan records.

The SQL analysis focuses on:

- Total number of loan records.
- Default and non-default loan counts.
- Default distribution.
- Average borrower income.
- Average loan amount.
- Credit score analysis.
- Loan purpose analysis.
- Employment type analysis.
- Default analysis by borrower characteristics.
- Financial risk pattern identification.

SQL provides an additional approach to analyzing structured loan data.

---

## 🤖 12. MACHINE LEARNING MODEL DEVELOPMENT

This project uses supervised machine learning classification techniques.

The target variable is:

`Default`

### Classification Algorithms

The project evaluates classification algorithms such as:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

### Model Development Process

- Feature and target separation.
- Training and testing dataset splitting.
- Numerical feature preprocessing.
- Categorical feature encoding.
- Missing value handling.
- Feature scaling where required.
- Machine learning pipeline creation.
- Model training.
- Model comparison.

The models are evaluated to identify their ability to classify loan default and non-default cases.

---

## 🔍 13. MODEL VALIDATION AND HYPERPARAMETER TUNING

Model validation helps understand how well a machine learning model performs on unseen data.

The project includes:

### Cross-Validation

Cross-validation is used to evaluate model stability across different data splits.

### Hyperparameter Tuning

The project explores:

- GridSearchCV
- RandomizedSearchCV
- StratifiedKFold

Hyperparameter tuning helps identify suitable model configurations.

---

## 📈 14. MODEL EVALUATION

Classification models are evaluated using multiple performance metrics.

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| Accuracy | Measures overall correct predictions |
| Precision | Measures correctness of positive predictions |
| Recall | Measures the proportion of actual positive cases identified |
| F1-Score | Harmonic mean of precision and recall |
| Confusion Matrix | Shows correct and incorrect classifications |
| ROC-AUC | Measures the model's ability to distinguish classes |

### Additional Evaluation

- Classification Report
- Confusion Matrix Visualization
- ROC Curve
- Model Comparison
- Cross-Validation Results

**Important:** Accuracy alone is not sufficient for evaluating an imbalanced loan default dataset. Precision, recall, F1-score, and ROC-AUC should also be considered.

---

## ⭐ 15. FEATURE IMPORTANCE ANALYSIS

Feature importance analysis helps understand which input variables contribute to model predictions.

The project includes:

- Random Forest Feature Importance.
- Permutation Feature Importance.
- Feature ranking.
- Important predictor identification.
- Feature contribution analysis.

These techniques help interpret the machine learning model.

---

## 💾 16. MODEL SAVING

After model development and evaluation, the trained model is saved using Joblib.

**Saved Model:**

`models/credit_risk_model.joblib`

The saved model can be loaded later for prediction without training the model again.

Example:

```python
import joblib

model = joblib.load(
    "models/credit_risk_model.joblib"
)

print("Model loaded successfully!")
```

The complete preprocessing and feature engineering steps must remain consistent with the training pipeline.

---

## 🌐 17. STREAMLIT APPLICATION

An interactive web application is developed using Streamlit.

The application provides a user interface for entering borrower information and generating model predictions.

### Application Features

- Interactive user input.
- Borrower financial information.
- Loan-related information.
- Model-based prediction.
- Prediction result display.
- User-friendly interface.

### Run the Application

```bash
python -m streamlit run app.py
```

After execution, Streamlit opens the application in a web browser.

**Note:** Model predictions are educational outputs and should not be used as the sole basis for real lending or financial decisions.

---

## 📁 18. PROJECT DIRECTORY STRUCTURE

```text
Credit_Risk_Loan_Default_Prediction/
│
├── data/
│   ├── Loan_default.csv
│   │
│   └── processed/
│       ├── cleaned_loan_data.csv
│       ├── feature_engineered_loan_data.csv
│       └── outlier_treated_loan_data.csv
│
├── models/
│   └── credit_risk_model.joblib
│
├── notebooks/
│   ├── Data Loading and Inspection
│   ├── Data Cleaning
│   ├── Exploratory Data Analysis
│   ├── Statistical Analysis
│   ├── Data Visualization
│   ├── Feature Engineering
│   ├── Outlier Treatment
│   ├── SQL Analysis
│   ├── Model Training
│   ├── Model Evaluation
│   ├── Cross Validation
│   ├── Hyperparameter Tuning
│   └── Model Saving
│
├── reports/
│   ├── cross_validation_results.csv
│   ├── data_cleaning_report.csv
│   ├── data_quality_report.csv
│   ├── hyperparameter_tuning_results.csv
│   ├── model_comparison.csv
│   ├── model_evaluation_results.csv
│   ├── permutation_feature_importance.csv
│   └── random_forest_feature_importance.csv
│
├── sql/
│   └── SQL analysis scripts
│
├── visualizations/
│   └── EDA charts and graphs
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: The directory structure above describes the main project components. Adjust notebook and SQL filenames to match the actual repository.*

---

## 🚀 19. INSTALLATION AND SETUP

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/JyotiAnalytics/data-science-credit-risk-loan-default-predictions.git
```

### Step 2: Navigate to Project Directory

```bash
cd data-science-credit-risk-loan-default-predictions
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

**Git LFS Requirement:** Since this repository contains large files, install Git LFS before cloning if you need to download the original dataset and saved model.

Git LFS installation:

https://git-lfs.com/

---

## 📋 20. KEY PROJECT DELIVERABLES

The project produces the following deliverables:

- Cleaned loan dataset.
- Processed loan dataset.
- Feature-engineered dataset.
- Outlier-treated dataset.
- Data quality report.
- Data cleaning report.
- Exploratory data analysis visualizations.
- SQL analysis scripts.
- Machine learning classification models.
- Model comparison report.
- Cross-validation report.
- Hyperparameter tuning report.
- Feature importance reports.
- Saved machine learning model.
- Interactive Streamlit application.

---

## 💡 21. KEY LEARNING OUTCOMES

Through this project, the following Data Science concepts are applied:

- Python programming.
- NumPy and Pandas.
- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Statistical analysis.
- Data visualization.
- Feature engineering.
- Outlier detection.
- SQL querying.
- Supervised machine learning.
- Classification algorithms.
- Model validation.
- Hyperparameter optimization.
- Model evaluation.
- Feature importance.
- Model deployment fundamentals.
- Git and GitHub version control.
- Git Large File Storage.

---

## 🔮 22. FUTURE IMPROVEMENTS

Potential future improvements include:

- Experiment with additional classification algorithms.
- Evaluate advanced ensemble learning techniques.
- Improve model interpretability using SHAP.
- Perform more detailed error analysis.
- Add interactive visualizations.
- Improve Streamlit application design.
- Add automated model monitoring.
- Develop a reproducible training pipeline.
- Explore cloud deployment.
- Add automated testing.

---

## ⚠️ 23. DISCLAIMER

This project is developed for educational, learning, and portfolio demonstration purposes.

The predictions generated by this machine learning model are experimental and should not be considered professional financial advice or used as the sole basis for real-world lending, credit approval, or financial decisions.

---

## 👨‍💻 24. AUTHOR

Jyoti Ranjan Bhanja

GitHub Profile:

https://github.com/JyotiAnalytics

Project Repository:

https://github.com/JyotiAnalytics/data-science-credit-risk-loan-default-predictions

---

## ⭐ 25. SUPPORT

If you find this project useful for learning Data Science, Python, SQL, or Machine Learning, consider giving the repository a ⭐ Star on GitHub.

**Thank you for visiting my Credit Risk & Loan Default Prediction project!**

---

### DATA SCIENCE | PYTHON | SQL | MACHINE LEARNING | EDA | STREAMLIT
