# Retail & E-commerce Customer Analytics — Week 1

## Project overview
This project demonstrates Week 1 of the Axlero Data Analytics internship Project 1: **Retail & E-commerce – Customer Segmentation and Churn Prediction**.

**Week 1 focus:** Data Ingestion & Exploratory Data Analysis (EDA), including data-quality checks, Pandas cleaning, initial distributions and sales trends.

> **Dataset disclosure:** `data/raw/retail_transactions.csv` is a synthetic sample generated for this practice project. It is not genuine company/customer data. Replace it with an authorized internship dataset if one is provided.

## Folder structure
```text
retail_customer_analytics_week1/
├── data/
│   ├── raw/          # Original CSV (keep unchanged)
│   ├── interim/      # Cleaned CSV and summary outputs
│   └── processed/    # Reserved for later project stages
├── notebooks/
│   └── 1.0-eda.ipynb
├── src/
│   └── eda.py
├── sql/
│   └── eda_queries.sql
├── reports/
│   └── figures/
├── requirements.txt
└── README.md
```

## Setup (Windows)
1. Install Python 3.9 or later.
2. Open Command Prompt in this project folder.
3. Create an environment:
   `py -m venv .venv`
4. Activate it:
   `.venv\Scripts\activate`
5. Install packages:
   `pip install -r requirements.txt`
6. Run the analysis:
   `python src/eda.py`
7. Open `notebooks/1.0-eda.ipynb` in Jupyter:
   `jupyter notebook`

## What the analysis does
- Loads the raw transaction CSV using Pandas.
- Reports data types, missing values and exact duplicate rows.
- Removes exact duplicate records only.
- Fills missing region values with `Unknown`.
- Fills missing quantity and unit price using their medians.
- Recalculates total amount as quantity × unit price.
- Flags high amounts using the IQR rule; it does not automatically delete outliers.
- Saves cleaned data and monthly sales summaries under `data/interim/`.
- Creates charts under `reports/figures/`.

## SQL
`sql/eda_queries.sql` contains PostgreSQL queries for row counts, unique customers, category sales, regional transactions and monthly sales. The SQL assumes the CSV has been imported into a PostgreSQL table named `retail_transactions`. PostgreSQL setup/import is a separate step; running the Python script does not require PostgreSQL.

## Week 1 scope boundary
RFM feature engineering and K-Means are Week 2. Churn prediction is Week 3. A Power BI/Tableau dashboard is Week 4. Do not claim those stages are completed in this Week 1 submission.

## Reproducibility
The raw input is retained unchanged. Run `python src/eda.py` from the project root to regenerate the cleaned CSV, summary and charts.

## Version control
Make genuine commits as you complete work. Do not fabricate past commit dates or contributions. Example:
- `Add raw retail transaction dataset`
- `Add Week 1 data quality checks and cleaning`
- `Add EDA charts and project documentation`
