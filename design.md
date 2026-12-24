# HarvestIQ – Data Foundation and Market Analytics

## 1. Project Overview

HarvestIQ is a data analytics project designed to analyze agricultural procurement data and compare purchase prices with mandi prices and MSP (Minimum Support Price).

The objective is to create a reliable data pipeline that cleans, validates, and transforms raw data into useful analytical tables and dashboards.

## 2. Data Flow

The project follows this workflow:

1. **Input Files:** Purchase records, mandi price data, and reference lookup files.
2. **Data Cleaning:** Handle missing values, duplicate records, incorrect data types, and inconsistent formats.
3. **Data Validation:** Check required columns, date formats, price values, and data quality.
4. **Data Transformation:** Calculate comparable purchase prices, including applicable mandi fees and transportation costs.
5. **Output Tables:** Store cleaned and validated data for analysis and dashboard reporting.

## 3. Expected Output Tables

- Cleaned purchase data
- Cleaned mandi price data
- Validated transaction data
- Price comparison table
- Monthly procurement summary

## 4. Key Measures

- Average purchase price
- Average mandi price
- Minimum Support Price (MSP)
- Transportation cost
- Mandi fees
- Price difference between gate and mandi
- Monthly procurement volume

## 5. Data Quality Checks

- Check for missing values.
- Identify duplicate records.
- Validate date formats.
- Check negative or invalid prices.
- Verify required columns.
- Check consistency between purchase and mandi records.

## 6. Technology Stack

- Python 3.11+
- DuckDB
- Polars / Pandas
- Pandera / Great Expectations
- Streamlit
- Git and GitHub

## 7. Expected Outcome

A reproducible data pipeline that processes agricultural procurement data, validates its quality, and generates reliable market price comparisons for business decision-making.

## 8. Client Approval

- Document Status: Draft – Ready for Submission
- Submission Date: Pending
- Client Approval Status: Pending

Development beyond the first data slice
will remain paused until client approval
or written permission is received.