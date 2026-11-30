
# Dataset Change Record

## 1. Baseline Release

- Dataset: Student Monthly Budget Transactions
- Release ID: v1.0.0
- Schema Version: 1.0
- Source: data/raw/sample_input.csv
- Record Count: 30
- Column Count: 7
- Status: Validated through GitHub Actions

The baseline release contains seven required fields:
transaction_id, date, description, amount, payment_method, category and transaction_type.

## 2. Proposed Schema-Compatible Change

Change ID: CR-01

Proposal: Add an optional field named `merchant_note`.

Description:
The new field may contain a short, non-sensitive note about a merchant or transaction. It is optional and does not change the meaning or validation of existing fields.

Impact:
- Existing seven fields remain unchanged.
- Existing processing logic can continue to use the original fields.
- The schema version would be updated from 1.0 to 1.1 if the change is approved.
- The change must pass schema and data quality tests before release.

Status: Proposed only. Not implemented or released.

## 3. Breaking Change Scenario

Change ID: CR-02

Proposal: Rename the existing `transaction_id` field to `record_id` without maintaining backward compatibility.

Impact:
- Existing ingestion and preprocessing scripts may fail.
- Data quality tests expecting `transaction_id` would fail.
- Downstream applications and documentation would require updates.

Decision: Reject direct implementation. A migration plan, updated contract, impact assessment and approval would be required before such a change.

## 4. Ethically Unacceptable Change

Change ID: CR-03

Proposal: Add real student bank account numbers or personal banking details to the dataset without consent or an approved purpose.

Impact:
- Creates privacy and financial data exposure risks.
- Conflicts with data minimisation principles.
- Increases the risk of unauthorised disclosure.

Decision: Rejected. Personal financial information must not be added to this academic demonstration dataset.

## 5. Review and Approval Process

All proposed changes must be reviewed by the dataset owner. The review must consider data quality, compatibility, privacy, security, ethical impact and related Assignment 1 requirements and risks.

A change can only be released after the data contract, scripts, tests, documentation and dataset metadata have been updated and validated.

## 6. Final Recommendation

CR-01 may be considered for a future release after validation and approval. CR-02 requires a controlled migration plan. CR-03 must be rejected because it introduces unacceptable privacy risks.
