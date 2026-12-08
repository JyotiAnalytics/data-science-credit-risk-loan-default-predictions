-- =====================================================
-- 04_Data_Analysis.sql
-- Default rate analysis on dbo.Loan_clean
-- Run each block separately (highlight + F5).
-- =====================================================

USE CompanyDB;
GO

DROP INDEX IF EXISTS IX_Loan_clean_IsDefault ON dbo.Loan_clean;
GO

ALTER TABLE dbo.Loan_clean ALTER COLUMN IsDefault INT;
GO

SELECT COLUMN_NAME, DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Loan_clean' AND COLUMN_NAME = 'IsDefault';
GO

CREATE INDEX IX_Loan_clean_IsDefault ON dbo.Loan_clean (IsDefault) INCLUDE (LoanAmount);
GO


-- 1. Overall portfolio
SELECT
    COUNT(*)                                                   AS total_loans,
    SUM(IsDefault)                                             AS defaulted_loans,
    CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))    AS default_rate_pct,
    SUM(CAST(LoanAmount AS BIGINT))                            AS total_loan_value,
    SUM(CASE WHEN IsDefault = 1 THEN CAST(LoanAmount AS BIGINT) ELSE 0 END) AS defaulted_loan_value
FROM dbo.Loan_clean;

-- 2. Default rate by AgeGroup
SELECT AgeGroup,
       COUNT(*) AS loans,
       SUM(IsDefault) AS defaults,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY AgeGroup
ORDER BY AgeGroup;

-- 3. Default rate by IncomeBand
SELECT IncomeBand,
       COUNT(*) AS loans,
       SUM(IsDefault) AS defaults,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY IncomeBand
ORDER BY IncomeBand;

-- 4. Default rate by CreditBand
SELECT CreditBand,
       COUNT(*) AS loans,
       SUM(IsDefault) AS defaults,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY CreditBand
ORDER BY CreditBand;

-- 5. Default rate by DTIBand
SELECT DTIBand,
       COUNT(*) AS loans,
       SUM(IsDefault) AS defaults,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY DTIBand
ORDER BY DTIBand;

-- 6. Default rate by InterestRate band
SELECT RateBand,
       COUNT(*) AS loans,
       SUM(IsDefault) AS defaults,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY RateBand
ORDER BY RateBand;

-- 7. Default rate by job tenure
SELECT TenureBand,
       COUNT(*) AS loans,
       SUM(IsDefault) AS defaults,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY TenureBand
ORDER BY default_rate_pct DESC;

-- 8. Default rate by each categorical column
SELECT 'EmploymentType' AS dimension, EmploymentType AS segment, COUNT(*) AS loans,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean GROUP BY EmploymentType
UNION ALL
SELECT 'Education', Education, COUNT(*),
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))
FROM dbo.Loan_clean GROUP BY Education
UNION ALL
SELECT 'MaritalStatus', MaritalStatus, COUNT(*),
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))
FROM dbo.Loan_clean GROUP BY MaritalStatus
UNION ALL
SELECT 'HasMortgage', HasMortgage, COUNT(*),
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))
FROM dbo.Loan_clean GROUP BY HasMortgage
UNION ALL
SELECT 'HasDependents', HasDependents, COUNT(*),
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))
FROM dbo.Loan_clean GROUP BY HasDependents
UNION ALL
SELECT 'LoanPurpose', LoanPurpose, COUNT(*),
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))
FROM dbo.Loan_clean GROUP BY LoanPurpose
UNION ALL
SELECT 'HasCoSigner', HasCoSigner, COUNT(*),
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))
FROM dbo.Loan_clean GROUP BY HasCoSigner
ORDER BY dimension, default_rate_pct DESC;

-- 9. Two-way view: employment type x co-signer
SELECT EmploymentType, HasCoSigner,
       COUNT(*) AS loans,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY EmploymentType, HasCoSigner
ORDER BY EmploymentType, HasCoSigner;

-- 10. Two-way view: age group x income band
SELECT AgeGroup, IncomeBand,
       COUNT(*) AS loans,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY AgeGroup, IncomeBand
ORDER BY AgeGroup, IncomeBand;

-- 11. Defaulters vs non-defaulters: average profile side by side
SELECT
    IsDefault,
    COUNT(*)                                       AS loans,
    CAST(AVG(Age * 1.0)            AS DECIMAL(6,1)) AS avg_age,
    CAST(AVG(Income * 1.0)         AS DECIMAL(10,0)) AS avg_income,
    CAST(AVG(LoanAmount * 1.0)     AS DECIMAL(10,0)) AS avg_loan_amount,
    CAST(AVG(CreditScore * 1.0)    AS DECIMAL(6,1)) AS avg_credit_score,
    CAST(AVG(MonthsEmployed * 1.0) AS DECIMAL(6,1)) AS avg_months_employed,
    CAST(AVG(InterestRate)         AS DECIMAL(5,2)) AS avg_interest_rate,
    CAST(AVG(DTIRatio)             AS DECIMAL(4,2)) AS avg_dti,
    CAST(AVG(LoanToIncome)         AS DECIMAL(5,2)) AS avg_loan_to_income
FROM dbo.Loan_clean
GROUP BY IsDefault;

-- 12. Default rate by loan term (months)
SELECT LoanTerm,
       COUNT(*) AS loans,
       CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY LoanTerm
ORDER BY LoanTerm;