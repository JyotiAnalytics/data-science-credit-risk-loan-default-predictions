-- =====================================================
-- 03_Data_Cleaning.sql
-- Builds dbo.Loan_clean from the raw table: trims text,
-- validates ranges, and adds analysis-ready bands.
-- The raw table dbo.Loan_default is never modified.
-- =====================================================

USE CompanyDB;
GO

-- 1. Validation checks on the raw table (every count should be 0)
SELECT
    SUM(CASE WHEN Age NOT BETWEEN 18 AND 100              THEN 1 ELSE 0 END) AS bad_age,
    SUM(CASE WHEN Income <= 0                             THEN 1 ELSE 0 END) AS bad_income,
    SUM(CASE WHEN LoanAmount <= 0                         THEN 1 ELSE 0 END) AS bad_loan_amount,
    SUM(CASE WHEN CreditScore NOT BETWEEN 300 AND 850     THEN 1 ELSE 0 END) AS bad_credit_score,
    SUM(CASE WHEN MonthsEmployed < 0                      THEN 1 ELSE 0 END) AS bad_months_employed,
    SUM(CASE WHEN InterestRate <= 0                       THEN 1 ELSE 0 END) AS bad_interest_rate,
    SUM(CASE WHEN DTIRatio < 0 OR DTIRatio > 1            THEN 1 ELSE 0 END) AS bad_dti,
    SUM(CASE WHEN [Default] NOT IN (0, 1)                 THEN 1 ELSE 0 END) AS bad_default_flag
FROM dbo.Loan_default;
GO

-- 2. Build the clean table
DROP TABLE IF EXISTS dbo.Loan_clean;
GO

SELECT
    LTRIM(RTRIM(LoanID))                         AS LoanID,

    -- Borrower profile
    Age,
    CASE
        WHEN Age < 25 THEN '18-24'
        WHEN Age < 35 THEN '25-34'
        WHEN Age < 45 THEN '35-44'
        WHEN Age < 55 THEN '45-54'
        WHEN Age < 65 THEN '55-64'
        ELSE '65+'
    END                                          AS AgeGroup,
    LTRIM(RTRIM(Education))                      AS Education,
    LTRIM(RTRIM(EmploymentType))                 AS EmploymentType,
    LTRIM(RTRIM(MaritalStatus))                  AS MaritalStatus,
    CASE WHEN CAST(HasMortgage AS VARCHAR(5)) IN ('1', 'Yes') THEN 'Yes' ELSE 'No' END                    AS HasMortgage,
    CASE WHEN CAST(HasDependents AS VARCHAR(5)) IN ('1', 'Yes') THEN 'Yes' ELSE 'No' END                  AS HasDependents,
    MonthsEmployed,
    CASE
        WHEN MonthsEmployed <= 12 THEN '0-1 yrs'
        WHEN MonthsEmployed <= 36 THEN '1-3 yrs'
        WHEN MonthsEmployed <= 72 THEN '3-6 yrs'
        ELSE '6+ yrs'
    END                                          AS TenureBand,

    -- Finances
    Income,
    CASE
        WHEN Income < 40000  THEN '1. Under 40k'
        WHEN Income < 70000  THEN '2. 40k-70k'
        WHEN Income < 100000 THEN '3. 70k-100k'
        ELSE                      '4. 100k+'
    END                                          AS IncomeBand,
    CreditScore,
    CASE
        WHEN CreditScore < 580 THEN '1. Poor (<580)'
        WHEN CreditScore < 670 THEN '2. Fair (580-669)'
        WHEN CreditScore < 740 THEN '3. Good (670-739)'
        WHEN CreditScore < 800 THEN '4. Very Good (740-799)'
        ELSE                        '5. Excellent (800+)'
    END                                          AS CreditBand,
    NumCreditLines,
    DTIRatio,
    CASE
        WHEN DTIRatio < 0.3 THEN '1. Under 0.3'
        WHEN DTIRatio < 0.5 THEN '2. 0.3-0.5'
        WHEN DTIRatio < 0.7 THEN '3. 0.5-0.7'
        ELSE                     '4. 0.7+'
    END                                          AS DTIBand,

    -- Loan terms
    LoanAmount,
    CAST(LoanAmount * 1.0 / NULLIF(Income, 0) AS DECIMAL(6,2)) AS LoanToIncome,
    InterestRate,
    CASE
        WHEN InterestRate < 8  THEN '1. Under 8%'
        WHEN InterestRate < 12 THEN '2. 8-12%'
        WHEN InterestRate < 16 THEN '3. 12-16%'
        WHEN InterestRate < 20 THEN '4. 16-20%'
        ELSE                        '5. 20%+'
    END                                          AS RateBand,
    LoanTerm,
    LTRIM(RTRIM(LoanPurpose))                    AS LoanPurpose,
    CASE WHEN CAST(HasCoSigner AS VARCHAR(5)) IN ('1', 'Yes') THEN 'Yes' ELSE 'No' END                    AS HasCoSigner,

    -- Target (renamed so it is not a reserved word)
    [Default]                                    AS IsDefault
INTO dbo.Loan_clean
FROM dbo.Loan_default
WHERE Age BETWEEN 18 AND 100
  AND Income > 0
  AND LoanAmount > 0
  AND CreditScore BETWEEN 300 AND 850
  AND [Default] IN (0, 1);
GO

ALTER TABLE dbo.Loan_clean ALTER COLUMN LoanID VARCHAR(20) NOT NULL;
GO

ALTER TABLE dbo.Loan_clean ADD CONSTRAINT PK_Loan_clean PRIMARY KEY (LoanID);
GO

-- 3. Index the columns used for grouping
CREATE INDEX IX_Loan_clean_IsDefault ON dbo.Loan_clean (IsDefault) INCLUDE (LoanAmount);
GO

-- 4. Reconcile: raw rows vs clean rows (they should match when the data has no bad rows)
SELECT
    (SELECT COUNT(*) FROM dbo.Loan_default) AS raw_rows,
    (SELECT COUNT(*) FROM dbo.Loan_clean)   AS clean_rows,
    (SELECT COUNT(*) FROM dbo.Loan_default) - (SELECT COUNT(*) FROM dbo.Loan_clean) AS rows_removed;

-- 5. Spot check
SELECT TOP 10 * FROM dbo.Loan_clean;