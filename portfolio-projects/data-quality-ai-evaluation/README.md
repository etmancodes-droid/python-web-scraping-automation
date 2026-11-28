# Data Quality & Arabic AI Evaluation Portfolio Sample

A reproducible project demonstrating data validation, cleaning, SQL checks, Excel reporting and evidence-based Arabic AI response evaluation.

## Contents
- data/transactions_raw.csv — synthetic transactions with deliberate data-quality issues.
- src/quality_pipeline.py — pandas validation and cleaning pipeline.
- sql/quality_checks.sql — SQL checks for duplicate IDs, invalid status, missing/negative amounts and revenue by city.
- AI_EVALUATION_RUBRIC.md — scoring rubric and evidence-based Arabic example.
- reports/ — generated issue list, clean dataset, summary JSON and Excel report.

## Run
```bash
python -m pip install pandas openpyxl
python src/quality_pipeline.py
```

All data is synthetic. This is a demonstration project, not client work.
