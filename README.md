# Real-Time Stock Market Data Pipeline

## Project Overview
This project implements an end-to-end Real-Time Stock Market Data Pipeline using Databricks, PySpark, Apache Airflow, and Finnhub API.

The pipeline extracts live stock market quote data and company profile information for 10 stock symbols, processes the data using the Medallion Architecture (Bronze, Silver, and Gold), and performs data quality checks.

Apache Airflow is used to orchestrate and monitor the Databricks workflow.

## Tech Stack
- Python
- PySpark
- Apache Airflow
- Databricks
- Finnhub REST API
- Delta Lake
- SQL
- Git & GitHub

## Architecture

Finnhub API → Data Extraction → Raw Landing Zone → Bronze Layer → Silver Layer → Gold Layer → Data Quality

Apache Airflow orchestrates the complete Databricks workflow.

## Project Features
- Real-time stock quote data extraction.
- Company profile data extraction.
- API integration using Finnhub.
- Incremental data ingestion.
- Bronze, Silver, and Gold Medallion Architecture.
- Data transformation using PySpark.
- Delta Lake storage.
- Data quality validation.
- Workflow orchestration using Apache Airflow.
- Failure and success email notifications.

## Stock Symbols
AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA, NFLX, AMD, ORCL.

## Project Structure

```text
Real_Time_Stock_Market_Data_Pipeline/
│
├── dags/
│   └── stock_market_pipeline.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Workflow
1. Extract stock quote data from Finnhub API.
2. Store raw JSON files in Databricks Volumes.
3. Ingest data into Bronze Layer.
4. Clean and transform data in Silver Layer.
5. Extract and process company profile information.
6. Generate business-ready Gold Layer data.
7. Perform data quality checks.
8. Orchestrate the workflow using Apache Airflow.

## Author
Brahmaji Mishra