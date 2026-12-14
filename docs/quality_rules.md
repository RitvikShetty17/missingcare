# Data-Quality Rules

| Rule | Check | Severity |
|---|---|---|
| R1 Required fields | Required columns must not be blank | High |
| R2 Unique ID | patient_id should appear once | High |
| R3 Full-row duplicates | Identical rows should not repeat | Medium |
| R4 Valid categories | Values must match the data dictionary | Medium |
| R5 Completeness | Share of non-blank cells per field and overall | Info |