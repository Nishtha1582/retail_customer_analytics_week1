# Week 1 EDA Report
## Retail & E-commerce – Customer Segmentation and Churn Prediction

### 1. Objective
The objective of Week 1 is to ingest transactional data, audit its quality, clean it with Pandas, and explore initial sales distributions. This prepares the data for Week 2 RFM feature engineering.

### 2. Dataset
The included dataset is a **synthetic demonstration dataset**, not real company data. It contains transaction IDs, customer IDs, transaction dates, product categories, regions, quantities, unit prices and transaction amounts.

### 3. Data quality and cleaning
Raw rows: 1202
Rows after exact duplicate removal: 1200
Exact duplicate rows removed: 2
Rows retained: 1200 (99.8%)
Total sales (recalculated): 6,367,051.52
Unique customers: 235
Unique transactions: 1200
High amount records flagged for review (IQR rule): 128
Top sales category: Electronics
Top transaction region: East

Cleaning decisions:
- Exact duplicate rows were removed.
- Missing region values were replaced with `Unknown`.
- Missing quantity and unit-price values were filled with their respective medians.
- Transaction amount was recalculated as quantity multiplied by unit price.
- Potential high-value outliers were flagged using the 1.5 × IQR rule and retained for review rather than automatically deleted.
- No broad row deletion was performed; the cleaned data retains 1200 records.

### 4. Exploratory analysis
The analysis produces:
- `figures/monthly_sales_trend.png` – monthly sales trend.
- `figures/sales_by_category.png` – total sales by product category.
- `figures/transactions_by_region.png` – transaction counts by region.

### 5. Initial business interpretation
Use the generated charts to identify which months show higher/lower sales, which product categories contribute the most revenue, and which regions generate more transactions. These are exploratory observations only; the synthetic dataset cannot support claims about real Axlero customers.

### 6. Limitations
The dataset is synthetic and relatively small. It does not represent verified customer behaviour or a real retailer's performance. PostgreSQL queries are supplied separately and require importing the CSV into a PostgreSQL table before execution.

### 7. Next steps
1. Replace the sample with the official internship dataset if supplied.
2. Load the authorized dataset into PostgreSQL and run the provided extraction queries.
3. Continue with Week 2 by calculating Recency, Frequency and Monetary metrics and applying K-Means clustering.
4. Continue maintaining genuine Git commits throughout the internship.

### 8. Deliverables included
- Raw sample CSV under `data/raw/`.
- Cleaned dataset and summary outputs under `data/interim/`.
- Documented Jupyter notebook `notebooks/1.0-eda.ipynb`.
- Python analysis script under `src/`.
- PostgreSQL query examples under `sql/`.
- EDA charts under `reports/figures/`.
