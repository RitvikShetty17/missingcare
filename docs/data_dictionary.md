# MissingCare Data Dictionary (synthetic data)

| Field | Type | Allowed values | Required |
|---|---|---|---|
| patient_id | string | unique per patient (P00001...) | Yes |
| age_group | category | 0-17, 18-34, 35-49, 50-64, 65+ | Yes |
| race_ethnicity | category | White, Black, Hispanic, Asian, Other | Yes |
| insurance_status | category | Private, Medicare, Medicaid, Uninsured | Yes |
| service_type | category | Primary Care, Behavioral Health, Maternal Health, Chronic Care | Yes |
| appointment_completed | category | Yes, No | Yes |
| follow_up_completed | category | Yes, No | No |
| outcome_status | category | Improved, Stable, Worsened | No (key audit field) |
| transportation_barrier | category | Yes, No | No |
| language_access | category | English, Interpreter Needed | No |

Demo data: synthetic, not for clinical, medical, insurance, or patient-care decisions.