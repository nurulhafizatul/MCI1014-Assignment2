
# Data Card: Student Monthly Budget Transactions

## 1. Dataset Purpose
This dataset is created for the AI-Assisted Monthly Student Budget Categoriser project. It is used to demonstrate data ingestion, preprocessing, validation and data quality monitoring.

## 2. Data Source and Ownership
- Source: Synthetic data generated for MCI1014 Assignment 2.
- Owner: Assignment author.
- Data type: Synthetic transaction records.
- Permitted use: Academic work, testing and demonstration only.
- No real student bank or financial records are used.

## 3. Data Consumers
The intended consumers are the student developer, data processing scripts, automated data quality tests and the proposed budget categorisation application.

## 4. Dataset Description
The dataset contains 30 synthetic transaction records with seven fields:
- transaction_id
- date
- description
- amount
- payment_method
- category
- transaction_type

The target field for the proposed categorisation application is `category`.

## 5. Data Assumptions
- Each transaction has a unique transaction ID.
- Transaction dates use YYYY-MM-DD format.
- Transaction amounts must be greater than zero.
- Payment methods and categories must follow the approved allowed values.
- All records in this sample represent expenses.

## 6. Privacy and Ethical Considerations
The dataset does not contain real names, bank account numbers, student IDs or other personal financial information. Data minimisation is applied by using only fields required for the project.

No external service or sponsor receives this dataset. Any future use of real financial data would require proper consent, access control, masking and approval.

## 7. Representation and Limitations
The dataset is small and synthetic. It may not represent the actual spending behaviour, income levels or financial circumstances of all students.

The sample contains only expense transactions and does not represent income, refunds or all possible payment methods. Therefore, it cannot be used to claim real-world AI classification accuracy or reliable financial forecasting performance.

## 8. Data Quality and Maintenance
The dataset is checked for schema consistency, missing values, duplicate transaction IDs, invalid dates, invalid amounts, invalid categories and prohibited sensitive-data fields.

The raw dataset is preserved. Preprocessing is performed through reproducible Python scripts, and the processed dataset is validated through GitHub Actions.

## 9. Approval and Usage Status
Status: Approved for academic demonstration using synthetic data only.

Any future change involving real personal financial information must be reviewed for privacy, consent, security and ethical risks before approval.
