"""
Week 1 EDA for Retail & E-commerce Customer Analytics.
Run from project root: python src/eda.py
The bundled raw dataset is synthetic and intended for learning/demo purposes.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "retail_transactions.csv"
INTERIM = ROOT / "data" / "interim"
FIGURES = ROOT / "reports" / "figures"
INTERIM.mkdir(parents=True, exist_ok=True)
FIGURES.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW)
print("RAW DATA SHAPE:", df.shape)
print("\nDATA TYPES:\n", df.dtypes)
print("\nMISSING VALUES:\n", df.isna().sum())
print("\nDUPLICATE ROWS:", int(df.duplicated().sum()))

# Remove exact duplicate rows; retain all other rows.
clean = df.drop_duplicates().copy()
clean["transaction_date"] = pd.to_datetime(clean["transaction_date"], errors="coerce")
clean["quantity"] = pd.to_numeric(clean["quantity"], errors="coerce")
clean["unit_price"] = pd.to_numeric(clean["unit_price"], errors="coerce")
clean["total_amount"] = pd.to_numeric(clean["total_amount"], errors="coerce")

# Fill missing categorical data with an explicit label.
clean["region"] = clean["region"].fillna("Unknown")
# Fill missing numeric values with the median (robust to extreme values).
for col in ["quantity", "unit_price"]:
    clean[col] = clean[col].fillna(clean[col].median())
# Recalculate transaction amount from quantity and unit price to keep arithmetic consistent.
clean["total_amount"] = clean["quantity"] * clean["unit_price"]

# Flag unusually high amounts using the IQR rule; do not automatically delete them.
q1, q3 = clean["total_amount"].quantile([0.25, 0.75])
iqr = q3 - q1
upper_bound = q3 + 1.5 * iqr
clean["high_amount_flag"] = clean["total_amount"] > upper_bound

clean.to_csv(INTERIM / "retail_transactions_cleaned.csv", index=False)

# Summary statistics
summary = clean[["quantity", "unit_price", "total_amount"]].describe().round(2)
summary.to_csv(INTERIM / "numeric_summary.csv")
monthly = (clean.set_index("transaction_date").resample("MS")["total_amount"]
           .sum().rename("monthly_sales").reset_index())
monthly.to_csv(INTERIM / "monthly_sales.csv", index=False)

# Plot 1: monthly sales
plt.figure(figsize=(10,5))
plt.plot(monthly["transaction_date"], monthly["monthly_sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month"); plt.ylabel("Sales amount")
plt.xticks(rotation=45); plt.tight_layout()
plt.savefig(FIGURES / "monthly_sales_trend.png", dpi=150); plt.close()

# Plot 2: sales by category
category = clean.groupby("product_category")["total_amount"].sum().sort_values(ascending=False)
plt.figure(figsize=(8,5))
category.plot(kind="bar")
plt.title("Total Sales by Product Category")
plt.xlabel("Product category"); plt.ylabel("Sales amount")
plt.xticks(rotation=30); plt.tight_layout()
plt.savefig(FIGURES / "sales_by_category.png", dpi=150); plt.close()

# Plot 3: orders by region
region = clean.groupby("region")["transaction_id"].count().sort_values(ascending=False)
plt.figure(figsize=(8,5))
region.plot(kind="bar")
plt.title("Number of Transactions by Region")
plt.xlabel("Region"); plt.ylabel("Transactions")
plt.tight_layout()
plt.savefig(FIGURES / "transactions_by_region.png", dpi=150); plt.close()

# A compact, reproducible text summary
report = [
    f"Raw rows: {len(df)}",
    f"Rows after exact duplicate removal: {len(clean)}",
    f"Exact duplicate rows removed: {len(df)-len(clean)}",
    f"Rows retained: {len(clean)} ({len(clean)/len(df):.1%})",
    f"Total sales (recalculated): {clean['total_amount'].sum():,.2f}",
    f"Unique customers: {clean['customer_id'].nunique()}",
    f"Unique transactions: {clean['transaction_id'].nunique()}",
    f"High amount records flagged for review (IQR rule): {int(clean['high_amount_flag'].sum())}",
    f"Top sales category: {category.index[0]}",
    f"Top transaction region: {region.index[0]}",
]
(INTERIM / "eda_summary.txt").write_text("\n".join(report), encoding="utf-8")
print("\\n".join(report))
print("\\nSaved cleaned data and charts. Review reports/figures and data/interim.")
