
# MCI1014 Assignment 2: DataOps Package

## Project Title
AI-Assisted Monthly Student Budget Categoriser

## 1. Project Overview
This project develops a controlled DataOps package for an AI-assisted student monthly budget categorisation application.

The system uses transaction data to organise student spending into categories such as Food, Transport, Education, Groceries and Entertainment.

The main purpose of this assignment is to demonstrate data ingestion, preprocessing, data quality validation, dataset documentation, versioning and automated execution.

## 2. Dataset Information
The project uses a synthetic dataset created for academic purposes.

- Raw dataset: `data/raw/sample_input.csv`
- Processed dataset: `data/processed/controlled_dataset.csv`
- Number of sample records: 30
- Number of columns: 7
- Dataset release: v1.0.0
- Schema version: 1.0

No real student banking or personal financial records are used.

## 3. Repository Structure

```text
MCI1014-Assignment2/
├── .github/
│   └── workflows/
│       └── data-quality.yml
├── data/
│   ├── raw/
│   │   └── sample_input.csv
│   └── processed/
│       └── controlled_dataset.csv
├── docs/
│   ├── data_dictionary.md
│   ├── data_card.md
│   ├── change_record.md
│   ├── traceability.csv
│   └── ai_usage_declaration.md
├── metadata/
│   ├── data_contract.json
│   ├── dataset_manifest.json
│   └── lineage.json
├── src/
│   ├── ingest.py
│   └── preprocess.py
├── tests/
│   └── test_data_quality.py
├── requirements.txt
└── README.md
```

## 4. Requirements
- Python 3.11
- pandas 2.2.3

Install the required library:

```bash
pip install -r requirements.txt
```

## 5. How to Run the Project

Run data ingestion:

```bash
python src/ingest.py
```

Run preprocessing:

```bash
python src/preprocess.py
```

Run data quality tests:

```bash
python -m unittest discover -s tests -v
```

The processed dataset is generated at:

`data/processed/controlled_dataset.csv`

## 6. Data Quality Validation
The project includes automated checks for:

1. Schema validation
2. Data completeness
3. Unique transaction IDs
4. Valid payment methods, categories and transaction amounts
5. Date format validation
6. Category distribution
7. Domain and ethical validation
8. Controlled failure testing for duplicate transaction IDs

## 7. Continuous Integration
GitHub Actions is used to automate the data quality workflow.

The workflow:
- Installs Python dependencies.
- Runs data quality tests.
- Executes data ingestion.
- Executes data preprocessing.
- Uploads the processed dataset as a workflow artifact.

Workflow file: `.github/workflows/data-quality.yml`

## 8. Data Governance and Ethics
The dataset contains synthetic records only. No actual personal financial information is included.

Data changes, validation rules and dataset releases are documented to support transparency, traceability and reproducibility.

## 9. Limitations
The dataset contains only 30 synthetic records. It is suitable for demonstrating the DataOps workflow but is not representative of the actual spending behaviour of all university students.

## 10. Repository
GitHub: https://github.com/nurulhafizatul/MCI1014-Assignment2
