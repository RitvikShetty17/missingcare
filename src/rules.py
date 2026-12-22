ALLOWED = {
    "age_group": ["0-17", "18-34", "35-49", "50-64", "65+"],
    "race_ethnicity": ["White", "Black", "Hispanic", "Asian", "Other"],
    "insurance_status": ["Private", "Medicare", "Medicaid", "Uninsured"],
    "service_type": ["Primary Care", "Behavioral Health", "Maternal Health", "Chronic Care"],
    "appointment_completed": ["Yes", "No"],
    "follow_up_completed": ["Yes", "No"],
    "outcome_status": ["Improved", "Stable", "Worsened"],
    "transportation_barrier": ["Yes", "No"],
    "language_access": ["English", "Interpreter Needed"],
}

REQUIRED = [
    "patient_id", "age_group", "race_ethnicity", "insurance_status",
    "service_type", "appointment_completed",
]

ID_COLUMN = "patient_id"

OUTCOME_COL = "outcome_status"
GROUP_COLUMNS = ["insurance_status", "race_ethnicity", "age_group",
                 "service_type", "language_access", "transportation_barrier"]

MIN_GROUP_SIZE = 30
GAP_CAUTION = 10
GAP_UNRELIABLE = 20
ALPHA = 0.05