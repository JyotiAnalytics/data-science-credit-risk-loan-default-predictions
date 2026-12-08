-- =====================================================
-- 02_Data_Exploration.sql
-- Understand the raw table before cleaning (SQL Server)
-- Run each block separately (highlight + F5).
-- =====================================================

USE CompanyDB;
GO



-- 1. Row count (expect 255347)
SELECT COUNT(*) AS total_rows FROM dbo.Loan_default;

-- 2. Preview
SELECT TOP 10 * FROM dbo.Loan_default;

-- 3. Column names and data types
SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Loan_default'
ORDER BY ORDINAL_POSITION;

-- 4. NULL count per column
SELECT
    SUM(CASE WHEN LoanID         IS NULL THEN 1 ELSE 0 END) AS null_LoanID,
    SUM(CASE WHEN Age            IS NULL THEN 1 ELSE 0 END) AS null_Age,
    SUM(CASE WHEN Income         IS NULL THEN 1 ELSE 0 END) AS null_Income,
    SUM(CASE WHEN LoanAmount     IS NULL THEN 1 ELSE 0 END) AS null_LoanAmount,
    SUM(CASE WHEN CreditScore    IS NULL THEN 1 ELSE 0 END) AS null_CreditScore,
    SUM(CASE WHEN MonthsEmployed IS NULL THEN 1 ELSE 0 END) AS null_MonthsEmployed,
    SUM(CASE WHEN NumCreditLines IS NULL THEN 1 ELSE 0 END) AS null_NumCreditLines,
    SUM(CASE WHEN InterestRate   IS NULL THEN 1 ELSE 0 END) AS null_InterestRate,
    SUM(CASE WHEN LoanTerm       IS NULL THEN 1 ELSE 0 END) AS null_LoanTerm,
    SUM(CASE WHEN DTIRatio       IS NULL THEN 1 ELSE 0 END) AS null_DTIRatio,
    SUM(CASE WHEN Education      IS NULL THEN 1 ELSE 0 END) AS null_Education,
    SUM(CASE WHEN EmploymentType IS NULL THEN 1 ELSE 0 END) AS null_EmploymentType,
    SUM(CASE WHEN MaritalStatus  IS NULL THEN 1 ELSE 0 END) AS null_MaritalStatus,
    SUM(CASE WHEN HasMortgage    IS NULL THEN 1 ELSE 0 END) AS null_HasMortgage,
    SUM(CASE WHEN HasDependents  IS NULL THEN 1 ELSE 0 END) AS null_HasDependents,
    SUM(CASE WHEN LoanPurpose    IS NULL THEN 1 ELSE 0 END) AS null_LoanPurpose,
    SUM(CASE WHEN HasCoSigner    IS NULL THEN 1 ELSE 0 END) AS null_HasCoSigner,
    SUM(CASE WHEN [Default]      IS NULL THEN 1 ELSE 0 END) AS null_Default
FROM dbo.Loan_default;

-- 5. Duplicate LoanIDs (expect 0 rows)
SELECT LoanID, COUNT(*) AS cnt
FROM dbo.Loan_default
GROUP BY LoanID
HAVING COUNT(*) > 1;

-- 6. Numeric summary
SELECT
    MIN(Age) AS min_age,                 MAX(Age) AS max_age,                 AVG(Age * 1.0) AS avg_age,
    MIN(Income) AS min_income,           MAX(Income) AS max_income,           AVG(Income * 1.0) AS avg_income,
    MIN(LoanAmount) AS min_loan,         MAX(LoanAmount) AS max_loan,         AVG(LoanAmount * 1.0) AS avg_loan,
    MIN(CreditScore) AS min_score,       MAX(CreditScore) AS max_score,       AVG(CreditScore * 1.0) AS avg_score,
    MIN(MonthsEmployed) AS min_months,   MAX(MonthsEmployed) AS max_months,
    MIN(InterestRate) AS min_rate,       MAX(InterestRate) AS max_rate,       AVG(InterestRate) AS avg_rate,
    MIN(DTIRatio) AS min_dti,            MAX(DTIRatio) AS max_dti
FROM dbo.Loan_default;


-- 7. Distinct values of the categorical columns
--    CAST to one text type so this works whether a column is text or bit (1/0).

SELECT 'Education'      AS column_name, CAST(Education      AS NVARCHAR(50)) AS value, COUNT(*) AS cnt FROM dbo.Loan_default GROUP BY Education
UNION ALL
SELECT 'EmploymentType', CAST(EmploymentType AS NVARCHAR(50)), COUNT(*) FROM dbo.Loan_default GROUP BY EmploymentType
UNION ALL
SELECT 'MaritalStatus',  CAST(MaritalStatus  AS NVARCHAR(50)), COUNT(*) FROM dbo.Loan_default GROUP BY MaritalStatus
UNION ALL
SELECT 'HasMortgage',    CAST(HasMortgage    AS NVARCHAR(50)), COUNT(*) FROM dbo.Loan_default GROUP BY HasMortgage
UNION ALL
SELECT 'HasDependents',  CAST(HasDependents  AS NVARCHAR(50)), COUNT(*) FROM dbo.Loan_default GROUP BY HasDependents
UNION ALL
SELECT 'LoanPurpose',    CAST(LoanPurpose    AS NVARCHAR(50)), COUNT(*) FROM dbo.Loan_default GROUP BY LoanPurpose
UNION ALL
SELECT 'HasCoSigner',    CAST(HasCoSigner    AS NVARCHAR(50)), COUNT(*) FROM dbo.Loan_default GROUP BY HasCoSigner
ORDER BY column_name, cnt DESC;

-- 8. Target balance: how many loans defaulted
SELECT
    [Default],
    COUNT(*) AS loans,
    CAST(100.0 * COUNT(*) / SUM(COUNT(*)) OVER () AS DECIMAL(5,2)) AS pct
FROM dbo.Loan_default
GROUP BY [Default];

-- 9. Median income and loan amount (SQL Server has no MEDIAN, so use PERCENTILE_CONT)
SELECT DISTINCT
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY Income)     OVER () AS median_income,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY LoanAmount) OVER () AS median_loan_amount
FROM dbo.Loan_default;