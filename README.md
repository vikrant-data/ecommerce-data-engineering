# E-Commerce Data Engineering Pipeline

An end-to-end data engineering project that extracts, transforms, validates, and loads e-commerce data into PostgreSQL and generates business analytics using SQL.

## Project Overview

This project demonstrates a complete ETL pipeline for e-commerce data.

The pipeline performs:

- Data extraction
- Data transformation
- Data loading into PostgreSQL
- Data quality validation
- Pipeline logging
- Business analytics using SQL

## Architecture

CSV Data
   ↓
Extract
   ↓
Transform
   ↓
Data Quality
   ↓
Load
   ↓
PostgreSQL
   ↓
Analytics SQL

## Tech Stack

- Python
- Pandas
- PostgreSQL
- Psycopg2
- SQL
- Git
- GitHub

## Project Structure

```text
ecommerce-data-engineering/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── sql/
│   ├── analytics/
│   ├── staging/
│   └── warehouse/
│
├── src/
│   ├── extract/
│   ├── transform/
│   ├── load/
│   ├── tests/
│   ├── utils/
│   │   └── logger.py
│   └── pipeline.py
│
├── logs/
│   └── pipeline.log
│
└── README.md