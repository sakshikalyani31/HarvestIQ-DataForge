## HarvestIQ – Data Foundation and Market Analytics

## 1. Project Overview

HarvestIQ is a data analytics project designed to analyze agricultural procurement data and compare purchase prices with mandi market prices and Minimum Support Prices (MSP).

The objective is to build a reliable and reproducible data pipeline that cleans, validates, transforms, and analyzes agricultural procurement records to generate useful business insights.

The project will use Python, DuckDB, Polars, and Streamlit to process data and present analytical results.

## 2. Data Sources

The project uses the following data sources:

1. **Purchase Data:** Twelve monthly purchase data files supplied by the client.
2. **Public Market Data:** Agricultural mandi prices obtained from the Agmarknet public market data portal.
3. **MSP Reference Data:** Official Minimum Support Price information for the relevant agricultural commodities and marketing seasons.

The source, download date, reporting period, commodity, market, and relevant fields will be recorded for each external dataset.

The actual downloaded market data files and their source details will be retained for reproducibility.

## 3. Data Flow and Processing Architecture

The proposed data pipeline follows these stages:

1. **Data Ingestion:** Load all twelve monthly client files and public market price files.
2. **Raw Data Storage:** Preserve original input files without modifying the source data.
3. **Data Cleaning:** Handle duplicate records, missing values, inconsistent formats, and invalid data.
4. **Data Validation:** Verify required columns, data types, dates, quantities, and price values.
5. **Data Transformation:** Standardize commodity names, market names, units, and comparable price measures where the source information supports conversion.
6. **Data Integration:** Match procurement records with relevant mandi prices and MSP reference values.
7. **Analytical Outputs:** Generate comparison tables and monthly procurement summaries.
8. **Dashboard:** Present the results through Streamlit.

DuckDB and Parquet will be used for structured storage and analytical processing.

## 4. Table Design and Construction

The following tables are proposed:

### 4.1 Raw Purchase Table

**Purpose:** Store the original purchase records from the twelve monthly files.

**Construction:**
- Load all twelve files.
- Preserve original columns and values.
- Add source filename and ingestion information.
- Retain original records for audit and traceability.

### 4.2 Cleaned Purchase Table

**Purpose:** Store standardized and validated purchase records.

**Construction:**
- Remove confirmed duplicate records while retaining an audit of removed records.
- Handle missing values according to client instructions.
- Standardize commodity and market names.
- Validate transaction dates, quantities, and prices.
- Flag records requiring further clarification.

### 4.3 Mandi Market Price Table

**Purpose:** Store public agricultural market price information.

**Construction:**
- Import available Agmarknet data.
- Standardize commodity, market, date, and price fields.
- Validate price values and reporting dates.
- Keep different soybean varieties separate where applicable.

### 4.4 MSP Reference Table

**Purpose:** Store official MSP values for relevant commodities and marketing seasons.

**Construction:**
- Import verified MSP reference values.
- Maintain commodity and marketing-season information.
- Validate numeric MSP values.
- Keep the source and effective season associated with each value.

### 4.5 Price Comparison Table

**Purpose:** Compare procurement prices with relevant mandi prices and MSP.

**Construction:**
- Use validated purchase records.
- Match commodity, market, and relevant reporting period.
- Apply the documented landed-cost adjustment.
- Compare prices only when their units and rate basis are comparable.
- Flag records where a reliable comparison cannot be made.

### 4.6 Monthly Procurement Summary

**Purpose:** Provide monthly procurement insights.

**Construction:**
- Aggregate validated procurement records by month and commodity.
- Calculate total procurement quantity.
- Calculate average purchase price.
- Summarize available mandi and MSP comparisons.

## 5. Row Accounting and Reconciliation

All twelve monthly purchase files must be accounted for during ingestion and processing.

The following approach will be used:

1. Record the filename and original row count of every input file.
2. Record the number of successfully loaded records.
3. Identify duplicate records.
4. Identify records with missing or invalid required fields.
5. Record records retained, transformed, flagged, or excluded.
6. Preserve a reason for every exclusion.
7. Compare the original row count with the final row disposition.

A row-level accounting report will maintain the following information:

| Field | Description |
|---|---|
| Source file | Original monthly filename |
| Input rows | Original number of records |
| Loaded rows | Successfully loaded records |
| Duplicate rows | Confirmed duplicate records |
| Invalid rows | Records failing validation |
| Retained rows | Records available for analysis |
| Excluded rows | Records excluded with reasons |

**Reconciliation rule:**

Input rows = Retained rows + Excluded rows.

Any transformation or duplicate removal will be recorded separately so that records are not silently lost.

## 6. Data Quality Checks

The following checks will be implemented:

- Required column validation.
- Missing value identification.
- Duplicate record identification.
- Date format and date range validation.
- Negative or invalid quantity checks.
- Negative or invalid price checks.
- Numeric data type validation.
- Commodity and market name consistency.
- Unit and rate-basis consistency.
- Purchase and mandi matching validation.
- MSP reference validation.

Records failing checks will be flagged and documented rather than silently discarded.

## 7. Key Measures and Calculations

The dashboard will include the following measures:

### 7.1 Average Purchase Price

Total purchase amount divided by total comparable purchase quantity.

### 7.2 Effective Purchase Price

Purchase amount divided by purchase quantity, subject to confirmation of the source rate basis and quantity units.

### 7.3 Landed Purchase Cost

Effective purchase price adjusted for applicable agent commission.

The client has specified an agent commission of ₹15 per quintal.

### 7.4 Average Mandi Price

Average available mandi price for the relevant commodity, market, and reporting period.

### 7.5 Minimum Support Price (MSP)

Official MSP applicable to the relevant commodity and marketing season.

### 7.6 Purchase versus Mandi Difference

Comparable purchase price minus mandi price.

### 7.7 Purchase versus MSP Difference

Comparable purchase price minus MSP.

### 7.8 Monthly Procurement Volume

Total validated procurement quantity grouped by month and commodity.

Price comparisons will be performed only after confirming compatible quantity units and rate bases.

## 8. Client-Confirmed Assumptions and Open Questions

The following instructions have been received from the client:

1. **Wet Moisture:** Use 14% for non-numeric wet moisture values and flag the affected records.
2. **Soybean Varieties:** Black soybean (Kali Soya) and yellow soybean must be treated as separate commodities.
3. **Agent Commission:** Include ₹15 per quintal in the mandi landed-cost calculation.
4. **Blank Market Fields:** Assign the market using the market named in the file and document the assumption.
5. **Dewas Purchases:** Compare Dewas purchases against Dewas market prices and record the reason.

Other unresolved items, including rate basis, bag weight, and unit conversions, will be investigated using the supplied files.

No unsupported bag-weight or rate-basis conversion will be assumed.

All unresolved assumptions, reasons, and decisions will be maintained in `decision_log.md`.

## 9. Project Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Missing purchase records | Maintain row-level reconciliation |
| Duplicate transactions | Identify and document duplicate records |
| Incorrect commodity matching | Standardize commodity names and varieties |
| Missing market information | Apply client-confirmed assumptions and flag records |
| Different quantity units | Verify units before comparison |
| Unclear rate basis | Inspect source files and document findings |
| Missing mandi prices | Flag unmatched records |
| Incorrect MSP reference | Verify commodity and marketing season |
| Incorrect moisture values | Apply the client-confirmed 14% assumption and flag records |

## 10. Technology Stack

- Python 3.11+
- DuckDB
- Polars / Pandas
- Parquet
- Pandera / Great Expectations
- Streamlit
- Docker
- Git and GitHub
- GitHub Actions

## 11. Expected Outcome

The expected outcome is a reproducible agricultural procurement analytics pipeline that:

- Processes all twelve monthly purchase files.
- Maintains complete row-level accounting.
- Cleans and validates procurement data.
- Integrates relevant mandi prices and MSP references.
- Calculates comparable purchase and market price measures.
- Produces analytical tables and dashboard reports.
- Documents assumptions, risks, and data quality issues.

## 12. Client Review and Development Status

- **Document Status:** Initially submitted to the client on 23 December 2026.
- **Client Receipt:** Confirmed by Ritika Jain on 23 December 2026.
- **Formal Design Approval:** Not yet provided.
- **Client Feedback:** The client indicated that formal design approval would not be provided at the initial stage and that comparison results would be reviewed when ready.
- **First Data Slice:** Written permission to proceed with the first purchase-versus-mandi data comparison was received on 23 December 2026.
- **Development Restriction:** Development beyond the first data slice will remain paused until the client provides approval.

All open assumptions and their reasons will be recorded in `decision_log.md`.

Any changes to the proposed design will be documented and communicated to the client.