
# Data Card

## 1. Dataset Overview
This dataset is a synthetic collection of student financial transactions developed for the AI-Assisted Monthly Student Budget Categoriser.

## 2. Purpose
The dataset supports the development and testing of a system that categorises student spending based on transaction details.

## 3. Data Source
The data was artificially generated for MCI1014 Assignment 2. It does not come from real students, bank accounts or e-wallet records.

## 4. Dataset Composition
The sample dataset contains 30 transaction records and 7 columns:
- transaction_id
- date
- description
- amount
- payment_method
- category
- transaction_type

## 5. Intended Use
The dataset is intended for:
- Testing data ingestion and preprocessing.
- Testing data quality rules.
- Demonstrating transaction categorisation.
- Supporting reproducible DataOps workflows.

## 6. Limitations
- The dataset contains only 30 records.
- The data is synthetic and may not represent actual student spending behaviour.
- The dataset is not suitable for drawing conclusions about the financial habits of the student population.
- The dataset does not represent all possible transaction categories or payment methods.

## 7. Ethical Considerations
No real personal or financial information is included. The use of synthetic data reduces privacy risks and avoids exposing sensitive student financial records.

## 8. Maintenance
Changes to the dataset must be documented through a change record and dataset manifest. Data quality checks must be performed before a new dataset release is accepted.
