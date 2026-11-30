
# Data Change Record and Impact Analysis

## Project
AI-Assisted Monthly Student Budget Categoriser

## Baseline Dataset Release

- Release ID: v1.0.0
- Schema Version: 1.0
- Source: data/raw/sample_input.csv
- Records: 30
- Columns: 7
- Status: Initial baseline release

The baseline dataset contains seven fields: transaction_id, date, description, amount, payment_method, category and transaction_type.

## Change 1: Schema-Compatible Change

### Proposed Change
Add an optional field named `merchant_note` to provide additional transaction descriptions.

### Change Type
Schema-compatible additive change.

### Impact Analysis
The new field is optional and does not change the existing seven fields. Existing records can continue to be processed without providing a value for this field.

### Compatibility
This change is backward-compatible if the field is nullable and the existing fields retain their original names, data types and meanings.

### Required Actions
- Update the data contract.
- Update the data dictionary.
- Update the preprocessing script to support the optional field.
- Run all data quality tests.
- Record a new dataset release after validation.

### Proposed Version
v1.1.0

### Approval Status
Proposed. Not implemented in the current dataset.

## Change 2: Breaking and Ethically Unacceptable Change

### Proposed Change
Add real student bank account numbers and personal banking details to the transaction dataset.

### Change Type
Ethically unacceptable change and data governance violation.

### Impact Analysis
This change introduces sensitive personal financial information and increases privacy, security and misuse risks.

It also changes the original data scope, which uses synthetic transaction records only.

### Compatibility
This change is not accepted. The addition of sensitive personal banking information violates the project's data privacy principles.

### Required Actions
- Reject the proposed change.
- Do not collect or publish real banking details.
- Continue using synthetic sample data.
- Maintain the existing data contract and privacy requirements.

### Approval Status
Rejected.

## Change Review Summary

| Item | Baseline | Compatible Change | Unacceptable Change |
|---|---|---|---|
| Release | v1.0.0 | Proposed v1.1.0 | Rejected |
| Data scope | 7 existing fields | Optional additional field | Sensitive banking details |
| Compatibility | Original contract | Backward-compatible | Not accepted |
| Decision | Retained | Proposed | Rejected |

## Conclusion

The change impact analysis demonstrates that new data fields can be introduced when they maintain backward compatibility and follow the data contract.

Changes involving sensitive personal financial information must be rejected to protect student privacy and maintain ethical data governance.
