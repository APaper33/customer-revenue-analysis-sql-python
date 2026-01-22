# Customer Revenue Analysis (SQL + Python)

## Project Overview
This project analyzes customer purchase data to calculate key revenue metrics using SQL and visualize results with Python.
The goal is to demonstrate:
- relational data modeling
- SQL joins and aggregations
- realistic business KPIs
- basic data visualizazion for analysis

## Dataset
The dataset simulates a small e-commerce system and consists of three tables:
- customers: customer information
- orders: customer orders
- order_items: products purchased within each order

The raw data is stored in CSV format and loaded into a SQLite database.

## Project Structure
```text
data/
  raw/                      # Raw CSV data
    customers.csv
    orders.csv
    order_items.csv
  ecommerce.db              # SQLite Databse
sql/
  queries.sql               # Analysis queries
  schema.sql                # Database schema
src/
  analysis.py               # Python analysis script
output/
  aov_per_country.png       # Bar charts
  revenue_per_country.png
README.md  
```

## Tools & Technologies
- SQL (SQLite)
- Python
- pandas
- matplotlib
- Git & GitHub

## Database Schema
The databse is created in SQLite using schema.sql

## SQL Analysis 
Total Revenue per Customer:  
