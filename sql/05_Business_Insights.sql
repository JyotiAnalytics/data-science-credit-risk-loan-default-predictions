-- =====================================================
-- 05_Business_Insights.sql
-- Turns the analysis into risk segments and business answers.
-- Findings in the exploration of this dataset:
--   * Strongest default drivers: age, interest rate, income,
--     job tenure, employment type, co-signer.
--   * Credit score and DTI ratio separate defaulters only weakly.
-- Run each block separately (highlight + F5).
-- =====================================================

USE CompanyDB;
GO

-- 1. Risk score view: simple points system built from the strongest drivers.
--    Higher score = riskier loan. Max possible = 14.
CREATE OR ALTER VIEW dbo.vw_Loan_RiskScore AS
SELECT
    c.*,
    (
        CASE WHEN Age < 25 THEN 3 WHEN Age < 35 THEN 2 WHEN Age < 45 THEN 1 ELSE 0 END
      + CASE WHEN InterestRate >= 20 THEN 3 WHEN InterestRate >= 16 THEN 2 WHEN InterestRate >= 12 THEN 1 ELSE 0 END
      + CASE WHEN Income < 40000 THEN 3 WHEN Income < 70000 THEN 1 ELSE 0 END
      + CASE WHEN MonthsEmployed <= 12 THEN 2 WHEN MonthsEmployed <= 36 THEN 1 ELSE 0 END
      + CASE WHEN EmploymentType = 'Unemployed' THEN 2
             WHEN EmploymentType IN ('Part-time', 'Self-employed') THEN 1 ELSE 0 END
      + CASE WHEN HasCoSigner = 'No' THEN 1 ELSE 0 END
    ) AS RiskScore
FROM dbo.Loan_clean AS c;
GO

-- 2. Does the score work? Default rate should climb as RiskScore rises.
SELECT
    RiskScore,
    COUNT(*) AS loans,
    SUM(IsDefault) AS defaults,
    CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.vw_Loan_RiskScore
GROUP BY RiskScore
ORDER BY RiskScore;

-- 3. Group scores into tiers a lender can act on
WITH tiered AS (
    SELECT *,
           CASE
               WHEN RiskScore <= 3  THEN '1. Low'
               WHEN RiskScore <= 6  THEN '2. Medium'
               WHEN RiskScore <= 9  THEN '3. High'
               ELSE                      '4. Very High'
           END AS RiskTier
    FROM dbo.vw_Loan_RiskScore
)
SELECT
    RiskTier,
    COUNT(*) AS loans,
    CAST(100.0 * COUNT(*) / SUM(COUNT(*)) OVER () AS DECIMAL(5,2)) AS pct_of_portfolio,
    CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct,
    SUM(CASE WHEN IsDefault = 1 THEN CAST(LoanAmount AS BIGINT) ELSE 0 END) AS defaulted_value
FROM tiered
GROUP BY RiskTier
ORDER BY RiskTier;

-- 4. Where is the money lost? Defaulted value by loan purpose.
SELECT
    LoanPurpose,
    COUNT(*) AS loans,
    SUM(IsDefault) AS defaults,
    SUM(CASE WHEN IsDefault = 1 THEN CAST(LoanAmount AS BIGINT) ELSE 0 END) AS defaulted_value,
    CAST(100.0 * SUM(CASE WHEN IsDefault = 1 THEN CAST(LoanAmount AS BIGINT) ELSE 0 END)
         / SUM(CAST(LoanAmount AS BIGINT)) AS DECIMAL(5,2)) AS pct_of_value_lost
FROM dbo.Loan_clean
GROUP BY LoanPurpose
ORDER BY defaulted_value DESC;

-- 5. Riskiest segments (age x employment x co-signer), ignoring tiny groups.
--    Lift = segment default rate divided by the overall default rate.
WITH overall AS (
    SELECT 1.0 * SUM(IsDefault) / COUNT(*) AS base_rate FROM dbo.Loan_clean
),
segments AS (
    SELECT
        AgeGroup, EmploymentType, HasCoSigner,
        COUNT(*) AS loans,
        1.0 * SUM(IsDefault) / COUNT(*) AS seg_rate
    FROM dbo.Loan_clean
    GROUP BY AgeGroup, EmploymentType, HasCoSigner
    HAVING COUNT(*) >= 500
)
SELECT TOP 10
    s.AgeGroup, s.EmploymentType, s.HasCoSigner, s.loans,
    CAST(100 * s.seg_rate AS DECIMAL(5,2)) AS default_rate_pct,
    CAST(s.seg_rate / o.base_rate AS DECIMAL(4,2)) AS lift_vs_average
FROM segments s
CROSS JOIN overall o
ORDER BY s.seg_rate DESC;

-- 6. Safest segments (same grouping, lowest default rate)
WITH overall AS (
    SELECT 1.0 * SUM(IsDefault) / COUNT(*) AS base_rate FROM dbo.Loan_clean
),
segments AS (
    SELECT
        AgeGroup, EmploymentType, HasCoSigner,
        COUNT(*) AS loans,
        1.0 * SUM(IsDefault) / COUNT(*) AS seg_rate
    FROM dbo.Loan_clean
    GROUP BY AgeGroup, EmploymentType, HasCoSigner
    HAVING COUNT(*) >= 500
)
SELECT TOP 10
    s.AgeGroup, s.EmploymentType, s.HasCoSigner, s.loans,
    CAST(100 * s.seg_rate AS DECIMAL(5,2)) AS default_rate_pct,
    CAST(s.seg_rate / o.base_rate AS DECIMAL(4,2)) AS lift_vs_average
FROM segments s
CROSS JOIN overall o
ORDER BY s.seg_rate ASC;

-- 7. What does a co-signer buy us? Default rate with and without, by employment type.
SELECT
    EmploymentType,
    CAST(100.0 * SUM(CASE WHEN HasCoSigner = 'Yes' THEN IsDefault END)
         / NULLIF(SUM(CASE WHEN HasCoSigner = 'Yes' THEN 1 END), 0) AS DECIMAL(5,2)) AS rate_with_cosigner,
    CAST(100.0 * SUM(CASE WHEN HasCoSigner = 'No'  THEN IsDefault END)
         / NULLIF(SUM(CASE WHEN HasCoSigner = 'No'  THEN 1 END), 0) AS DECIMAL(5,2)) AS rate_without_cosigner
FROM dbo.Loan_clean
GROUP BY EmploymentType
ORDER BY EmploymentType;

-- 8. Are high interest rates a symptom or a cause? Rate is probably set from risk,
--    so compare the rate bands within each credit band.
SELECT
    CreditBand, RateBand,
    COUNT(*) AS loans,
    CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct
FROM dbo.Loan_clean
GROUP BY CreditBand, RateBand
ORDER BY CreditBand, RateBand;

-- 9. Rank loan purposes by default rate within each employment type (window function)
SELECT *
FROM (
    SELECT
        EmploymentType, LoanPurpose,
        COUNT(*) AS loans,
        CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2)) AS default_rate_pct,
        RANK() OVER (PARTITION BY EmploymentType
                     ORDER BY 1.0 * SUM(IsDefault) / COUNT(*) DESC) AS risk_rank
    FROM dbo.Loan_clean
    GROUP BY EmploymentType, LoanPurpose
) ranked
ORDER BY EmploymentType, risk_rank;

-- 10. Executive summary: one row for a dashboard header
SELECT
    COUNT(*)                                                    AS total_loans,
    CAST(100.0 * SUM(IsDefault) / COUNT(*) AS DECIMAL(5,2))     AS default_rate_pct,
    SUM(CASE WHEN IsDefault = 1 THEN CAST(LoanAmount AS BIGINT) ELSE 0 END) AS defaulted_value,
    CAST(100.0 * SUM(CASE WHEN IsDefault = 1 THEN CAST(LoanAmount AS BIGINT) ELSE 0 END)
         / SUM(CAST(LoanAmount AS BIGINT)) AS DECIMAL(5,2))     AS pct_of_value_lost
FROM dbo.Loan_clean;