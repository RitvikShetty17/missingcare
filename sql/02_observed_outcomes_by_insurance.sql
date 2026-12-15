SELECT
    insurance_status,
    COUNT(outcome_status) AS outcomes_recorded,
    ROUND(100.0 * SUM(CASE WHEN outcome_status = 'Improved' THEN 1 ELSE 0 END)
          / COUNT(outcome_status), 1) AS pct_improved
FROM patients_clean
GROUP BY insurance_status
ORDER BY insurance_status;