-- PostgreSQL examples for the Week 1 retail analytics project.
-- First create/import a table named retail_transactions using the raw CSV.
-- In pgAdmin: right-click the database > Import/Export Data, or use COPY with a local server path.

SELECT COUNT(*) AS total_rows
FROM retail_transactions;

SELECT COUNT(DISTINCT customer_id) AS unique_customers
FROM retail_transactions;

SELECT product_category, SUM(total_amount) AS sales
FROM retail_transactions
GROUP BY product_category
ORDER BY sales DESC;

SELECT region, COUNT(*) AS transaction_count
FROM retail_transactions
GROUP BY region
ORDER BY transaction_count DESC;

SELECT DATE_TRUNC('month', transaction_date::date) AS sales_month,
       SUM(total_amount) AS monthly_sales
FROM retail_transactions
GROUP BY sales_month
ORDER BY sales_month;

SELECT
  COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_ids,
  COUNT(*) FILTER (WHERE total_amount IS NULL) AS missing_amounts
FROM retail_transactions;
