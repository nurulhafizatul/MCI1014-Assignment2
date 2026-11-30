
# Data Dictionary

## Project
AI-Assisted Monthly Student Budget Categoriser

## Dataset Description
This dataset contains synthetic student financial transactions. It is created for academic purposes and does not contain real personal or financial information.

## Data Fields

| Field | Data Type | Description | Example |
|---|---|---|---|
| transaction_id | String | Unique identifier for each transaction | T001 |
| date | Date | Date of the transaction (YYYY-MM-DD) | 2026-11-01 |
| description | String | Short description of the transaction | Lunch |
| amount | Number | Transaction amount in RM | 8.50 |
| payment_method | String | Method used to make payment | E-wallet |
| category | String | Spending category | Food |
| transaction_type | String | Indicates whether the transaction is an expense or income | Expense |

## Allowed Values

### Payment Method
- Cash
- E-wallet
- Bank Transfer

### Category
- Food
- Transport
- Education
- Groceries
- Entertainment

### Transaction Type
- Expense
- Income

## Data Rules
1. Every transaction must have a unique transaction_id.
2. All fields must contain values.
3. The date must follow YYYY-MM-DD format.
4. The amount must be a positive number.
5. Payment method, category and transaction type must follow the allowed values in the data contract.

## Data Privacy
All records are synthetic sample data. No actual student banking details, account numbers or personal financial records are used.
