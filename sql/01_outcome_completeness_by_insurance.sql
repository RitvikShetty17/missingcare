SELECT
    insurance_status,
    COUNT(*) AS records,
    COUNT(outcome_status) AS outcomes_recorded,
    ROUND(100.0 * COUNT(outcome_status) / COUNT(*), 1) AS outcome_completeness_pct
FROM patients_clean
GROUP BY insurance_status
ORDER BY outcome_completeness_pct;