# SWYNEX SQL Database Development Internship - Task 02: Write SQL Queries

## Workflow
practice-data.csv (24 fictional orders) -> customers, products, orders tables (SQLite) -> join and grouped revenue queries -> results and validation.

## Files
- practice-data.csv: supplied input, unchanged
- queries.sql: five queries (join, revenue by customer, product and status, closed revenue)
- run_queries.py: builds an in-memory database, runs the queries, writes the outputs
- query-results.txt: observed output
- validation-results.csv: expected, observed, evidence and result

## Setup
Needs Python 3 (standard library only). Run in this folder: `python run_queries.py`

## Assumptions
- Revenue = quantity * price, treating price as a unit price.
- No currency is supplied, so none is shown.
- Q1 to Q4 include all statuses (order value). Q5 counts closed orders only.

## Limitations
- One product per order.
- In this data each customer always buys the same-numbered product, so customer and product totals are identical.
- Customers and products have IDs only, no names.
