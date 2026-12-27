# HarvestIQ – Data Foundation and Market Analytics

## 1. Project Overview

HarvestIQ is an agricultural procurement analytics project for Malwa Soya Processors Pvt. Ltd.

The project aims to analyze agricultural procurement records and compare plant gate purchase prices with mandi market prices and Minimum Support Price (MSP).

The objective is to build a reliable, reproducible data pipeline that cleans, validates, transforms, and analyzes procurement data to provide useful business insights.

The project will help the client understand:
- Whether gate purchases or mandi purchases are more economical.
- How mandi fees, agent commission, and transportation affect landed cost.
- How moisture and foreign matter affect purchase prices.
- Whether purchases are above or below MSP.
- How procurement patterns change over time.

## 2. Project Scope

### Included
- Loading all twelve monthly purchase files.
- Cleaning and validating purchase records.
- Daily public mandi prices and arrivals for Indore and Dewas.
- MSP comparison.
- Standard quality adjustment.
- Mandi landed-cost calculation.
- Procurement and quality analysis.
- Streamlit dashboard.
- Data quality note and findings report.

### Excluded
- Oil and meal yield analysis.
- Commodity exchange hedging.
- Price and arrivals forecasting, which belongs to a future release.

## 3. Data Sources

The project uses the following sources:

### 3.1 Client Purchase Data

Twelve monthly purchase ledger files supplied by the client, covering December 2025 to November 2026.

The original dataset contains 4,267 rows.

Important columns include:
- TXN_NO
- TXN_DATE
- TYPE
- PARTY_CODE
- PARTY_NAME
- VARIETY
- GRADE
- QTY
- UNIT
- RATE
- AMOUNT
- MARKET
- PAY_DATE
- MOISTURE
- FOREIGN_MATTER

Original input files will be preserved without manual modification.

### 3.2 Public Market Data

Source: Agmarknet public agricultural market data portal.

Required information:
- Daily modal soybean prices.
- Daily arrivals.
- Market name.
- Commodity and variety.
- Reporting date.

Markets:
- Indore APMC.
- Dewas APMC.

The public market data will cover the same twelve-month reporting period as the purchase records.

For traceability, the pipeline will record:
- Source name and download location.
- Download date.
- Reporting period.
- Market.
- Missing reporting days.

### 3.3 MSP Reference Data

Official Minimum Support Price information for yellow soybean for the relevant Kharif marketing season will be collected and verified.

The MSP table will record:
- Commodity.
- Marketing season.
- MSP value.
- Unit.
- Official source.
- Applicable period.

Black soybean will not be compared with yellow soybean MSP.

## 4. Data Flow and Processing Architecture

The proposed data pipeline follows these stages:

1. **Data Ingestion:** Load all twelve monthly purchase files.
2. **Raw Data Storage:** Preserve original source records.
3. **Data Profiling:** Inspect columns, data types, missing values, duplicates, and inconsistent formats.
4. **Data Cleaning:** Standardize dates, quantities, commodity names, markets, and price fields.
5. **Data Validation:** Run required checks on every processing run.
6. **Data Transformation:** Convert quantities and prices into consistent units.
7. **Quality Adjustment:** Calculate purchase prices on the standard quality basis.
8. **Data Integration:** Connect purchase records with relevant mandi prices and MSP.
9. **Analytical Processing:** Calculate procurement measures and cost comparisons.
10. **Dashboard:** Present validated results using Streamlit.

DuckDB and Parquet will be used for structured storage and analytical processing. Polars will be used for data transformation and cleaning.

## 5. Table Design and Construction

The following tables will be created.

### 5.1 Raw Purchase Table

**Purpose:** Preserve the original purchase records.

Construction:
- Load all twelve monthly files.
- Preserve original columns and values.
- Add source filename and source row number.
- Maintain ingestion information.
- Do not modify original source values.

### 5.2 Cleaned Purchase Table

**Purpose:** Store standardized and validated purchase records.

Construction:
- Standardize transaction dates.
- Convert quantities into quintals.
- Standardize rate units.
- Identify exact duplicates and test rows.
- Handle missing values according to client instructions.
- Standardize commodity and market names.
- Preserve original values alongside corrected values.
- Add quality and validation flags.

### 5.3 Farmer Table

**Purpose:** Maintain farmer information using codes.

Construction:
- Use PARTY_CODE as the identification reference.
- Keep personal information such as farmer names and mobile numbers restricted to raw source files.
- Use codes in analytical outputs.

### 5.4 Agent Table

**Purpose:** Maintain agent information using codes.

Construction:
- Identify agents through available party codes.
- Keep personal details restricted to raw data.
- Use agent codes in analytical tables.

### 5.5 Buy Point Table

**Purpose:** Maintain procurement locations.

Construction:
- Standardize plant gate, Indore mandi, and Dewas mandi.
- Handle blank market fields using the client-confirmed market assignment assumption.
- Document assigned values and reasons.

### 5.6 Calendar Table

**Purpose:** Support date-based analysis.

Construction:
- Generate a calendar covering the reporting period.
- Include transaction dates, months, weeks, and years.
- Connect purchase and market data through reporting dates.

### 5.7 Daily Public Price Table

**Purpose:** Store public market prices and arrivals.

Construction:
- Load daily Agmarknet data.
- Standardize commodity, market, date, and price fields.
- Maintain daily modal prices and arrivals.
- Record download information and missing market dates.

### 5.8 MSP Reference Table

**Purpose:** Maintain official MSP values.

Construction:
- Store verified MSP values.
- Maintain commodity and marketing season.
- Record source and effective period.

### 5.9 Price Comparison Table

**Purpose:** Compare purchase prices with mandi prices and MSP.

Construction:
- Use validated purchase records.
- Match relevant market, commodity, and date.
- Apply standard quality adjustments.
- Include separate mandi fee, agent commission, and transportation adjustments.
- Flag records where a valid comparison cannot be made.

### 5.10 Monthly Procurement Summary

**Purpose:** Provide monthly procurement insights.

Construction:
- Aggregate validated purchases by month and commodity.
- Calculate total procurement volume.
- Calculate average purchase prices.
- Summarize mandi and MSP comparisons.

All analytical tables will be generated using documented and reproducible transformations.

## 6. Row Accounting and Reconciliation

The original client dataset contains 4,267 rows across twelve monthly files.

Every input row must be accounted for.

Each row will receive a traceable source filename and source row number.

Rows will be classified into three categories:

1. **Loaded:** Records loaded without correction.
2. **Loaded with correction:** Records loaded after a documented transformation or correction.
3. **Set aside:** Exact duplicates, test rows, invalid records, or records that cannot be safely processed, with a recorded reason.

The row-accounting report will include:

| Field | Description |
|---|---|
| Source file | Original monthly filename |
| Input rows | Original row count |
| Loaded rows | Records successfully loaded |
| Corrected rows | Records loaded with documented corrections |
| Set-aside rows | Records excluded from analysis |
| Duplicate rows | Confirmed exact duplicates |
| Invalid rows | Records failing validation |
| Final reconciliation | Verification of all original rows |

**Reconciliation rule:**

Total input rows = Loaded without correction + Loaded with correction + Set aside.

Duplicate and invalid counts will be reported as reasons or subsets of the set-aside category where applicable, not added again to the total.

The reconciliation must be performed separately for each monthly file and for the complete dataset.

No record will be silently deleted.

## 7. Quantity and Price Standardization

All purchase quantities will be converted into quintals.

Client-confirmed business rules:

- One bag = 60 kg.
- 100 kg = 1 quintal.
- A rate below 100 is treated as per kg.
- Otherwise, the rate is treated as per quintal.

Conversion:

- Quantity in quintals = Quantity in kg / 100.
- Quantity in quintals = Number of bags × 0.6.
- Price per quintal = Price per kg × 100.

Original quantity, unit, and rate values will be retained for audit purposes.

Rate basis and calculated values will be validated against available transaction amounts. Records that cannot be interpreted reliably will be flagged rather than assigned an unsupported conversion.

Public Agmarknet prices, which are reported per quintal, will be maintained in the same unit before comparison.

## 8. Standard Quality Basis and Moisture Handling

All purchase prices will be evaluated on the client's confirmed standard quality basis:

- Standard moisture: 14%.
- Standard foreign matter: 2%.

The 14% moisture standard replaces the original 10% standard following Ritika's written clarification on 27 December 2026.

### 8.1 Moisture Handling

The confirmed moisture rules are:

- Use 14% as the standard moisture basis for comparison and adjustment.
- Flag all rows where recorded moisture is above 14%.
- Treat non-numeric "wet" moisture values as 14%, as previously instructed by the client.
- Preserve the original moisture value.
- Add a flag identifying assumed 14% values.
- Include affected rows in the data quality report.
- Flag other missing or unclear moisture values rather than inventing values.

### 8.2 Foreign Matter Handling

- Standard foreign matter: 2%.
- Standardize foreign matter values where a reliable numeric value is available.
- Text values such as "high" will be flagged for review rather than assigned an invented percentage.
- Preserve original foreign matter values.

### 8.3 Quality Deduction Rule

Every full percentage point above the confirmed standard moisture or foreign matter limit results in a 1% weight deduction.

The calculation will use:

Moisture deduction percentage = Full percentage points above 14% moisture.

Foreign matter deduction percentage = Full percentage points above 2% foreign matter.

Total quality deduction percentage = Moisture deduction percentage + Foreign matter deduction percentage.

Adjusted quantity = Original quantity × (1 − Total quality deduction percentage / 100).

The resulting payable quantity will be expressed in quintals.

Price on standard quality basis = Comparable purchase value / Adjusted quantity.

The quality adjustment will be calculated only when both required quality values can be interpreted reliably. Otherwise, the row will be flagged and excluded from the quality-adjusted comparison until resolved.

Rows above 14% moisture will be clearly flagged in the analytical output and data quality report.

## 9. Black and Yellow Soybean Treatment

Black soybean (Kali Soya) and yellow soybean will be treated as separate commodities.

- Black soybean will be identified and stored separately.
- Black soybean will not be compared with yellow soybean mandi prices.
- Black soybean will not be compared with yellow soybean MSP.
- Yellow soybean will be compared against relevant yellow soybean market prices and MSP.

This prevents incorrect commodity matching and misleading comparisons.

## 10. Mandi Landed-Cost Adjustment

Mandi purchases will include the following separate cost components.

| Cost component | Indore | Dewas |
|---|---:|---:|
| Mandi fee | 1.5% of value | 1.5% of value |
| Agent commission | ₹15/quintal | ₹15/quintal |
| Transportation | ₹40/quintal | ₹60/quintal |

These values are based on the client Business Requirements Document and Ritika's written clarification.

### 10.1 Calculation

Mandi fee per quintal = Base mandi price per quintal × 1.5%.

Mandi landed cost per quintal =

Base mandi price per quintal
+ Mandi fee per quintal
+ Agent commission per quintal
+ Transportation cost per quintal.

Each adjustment will be stored as a separate measure for traceability.

### 10.2 Gate-versus-Mandi Comparison

The comparison will use:

- Gate purchase price on the standard quality basis.
- Mandi purchase price on the same standard quality basis.
- Mandi fee.
- Agent commission.
- Transportation cost.

The adjusted mandi landed cost will be compared with the quality-adjusted gate purchase price.

This ensures that the comparison accounts for quality differences and the applicable mandi costs.

Where required source values are unavailable, the comparison will be flagged rather than calculated using invented amounts.

## 11. Key Measures and Calculations

Each measure will be defined once and calculated in one place.

### 11.1 Purchase Price per Quintal

Purchase value divided by comparable purchase quantity.

### 11.2 Standard Quality Purchase Price

Purchase value divided by quality-adjusted payable quantity.

### 11.3 Mandi Fee per Quintal

Base mandi price multiplied by 1.5%.

### 11.4 Agent Commission per Quintal

₹15 per quintal.

### 11.5 Transportation Cost per Quintal

- Indore: ₹40.
- Dewas: ₹60.

### 11.6 Mandi Landed Cost

Base mandi price plus mandi fee, agent commission, and transportation.

### 11.7 Gate-versus-Mandi Difference

Quality-adjusted gate price minus quality-adjusted mandi landed cost.

### 11.8 MSP Comparison

Compare the applicable quality-adjusted purchase price with the verified yellow soybean MSP.

### 11.9 Share of Purchases Below MSP

Percentage of eligible purchases below MSP, grouped by week.

### 11.10 Days to Pay Farmers

Difference between the purchase transaction date and payment date, where both dates are available and valid.

### 11.11 Monthly Procurement Volume

Total validated procurement quantity grouped by month and commodity.

### 11.12 Quality Deduction Measures

Calculate expected quality deductions and identify records where actual deductions differ from the documented rule.

## 12. Data Quality Checks

The following checks will be implemented and run on every processing run.

### 12.1 File-Level Checks
- Confirm that all twelve expected monthly files are present.
- Verify file readability.
- Record original row counts.
- Verify required columns.

### 12.2 Transaction Checks
- Identify exact duplicates.
- Identify test rows.
- Validate transaction dates.
- Validate party codes.
- Check missing values.
- Check transaction types.

### 12.3 Quantity and Price Checks
- Validate quantity units.
- Convert quantities into quintals.
- Validate rate basis.
- Check negative or invalid quantities.
- Check negative or invalid prices.
- Compare available transaction amounts with calculated values.

### 12.4 Quality Checks
- Validate moisture values.
- Validate foreign matter values.
- Flag assumed 14% moisture values.
- Calculate expected quality deductions.
- Identify records where actual deductions differ from the business rule.

### 12.5 Market Data Checks
- Validate market names.
- Validate commodity matching.
- Validate reporting dates.
- Check missing market days.
- Validate modal prices and arrivals.
- Verify unit consistency.

### 12.6 Analytical Checks
- Confirm that black soybean is excluded from yellow soybean comparisons.
- Confirm that gate and mandi prices use the same quality basis.
- Confirm that mandi fee and agent commission are separately included.
- Confirm that transportation rates match the relevant market.
- Confirm that MSP comparisons use the correct commodity and season.

A failed mandatory validation will stop the processing run with a clear error message.

All data quality problems and their affected row counts will be recorded in a data quality note.

### 12.7 BRD Requirement Traceability

The following table maps the Business Requirements Document requirements to the planned validation checks and analytical measures.

| BRD Requirement | Requirement | Design implementation |
|---|---|---|
| R1 | Load all twelve monthly files | File-level checks and source row counts |
| R2 | Account for every source row | Row-level reconciliation in Section 6 |
| R3 | Validate required columns and data | Mandatory validation checks in Section 12 |
| R4 | Identify duplicates and test rows | Duplicate and test-row identification |
| R5 | Standardize purchase quantities | Bag, kg, and quintal conversions in Section 7 |
| R6–R8 | Obtain and validate public mandi data | Daily Agmarknet prices, arrivals, sources, and missing-day checks |
| R9–R11 | Construct analytical tables and define measures | Table design in Section 5 and measures in Section 11 |
| R12–R13 | Compare prices on standard quality basis and calculate mandi landed cost | Quality adjustment in Section 8 and cost adjustment in Section 10 |
| R14 | Calculate purchases below MSP by week | Weekly below-MSP measure in Section 11 |
| R15 | Calculate days to pay farmers | Payment measure in Section 11 |
| R16–R17 | Analyze quality values and deduction differences | Quality checks in Sections 8 and 12 |
| R18–R19 | Compare gate and mandi prices and display results | Price comparison and dashboard in Sections 10 and 13 |
| R20 | Prepare findings report | Findings report in Section 13 |
| R21 | Prepare data quality note | Data quality checks and reporting in Section 12 |

Each requirement will be validated against the corresponding output before project completion. Any requirement that cannot be fulfilled because of missing or unresolved source information will be documented rather than silently omitted.

## 13. Dashboard and Reporting

A Streamlit dashboard will be developed for business users.

It will include:

- Gate versus mandi landed-cost comparison.
- Monthly procurement volume.
- Average purchase price.
- Daily mandi modal prices and arrivals.
- MSP comparison.
- Share of purchases below MSP by week.
- Moisture and foreign matter analysis.
- Quality deduction differences.
- Data quality and missing-record summary.

The dashboard will be designed for desktop and mobile viewing.

The findings report will contain no more than six pages, with each finding traceable to an analytical table.

## 14. Project Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Missing purchase records | Maintain complete row-level reconciliation |
| Duplicate transactions | Identify, list, and document exact duplicates |
| Incorrect quantity units | Convert all quantities to quintals |
| Unclear rate basis | Apply client rules and flag exceptions |
| Missing moisture values | Apply confirmed 14% assumption to wet values and flag |
| Unclear foreign matter | Flag unclear values instead of inventing percentages |
| Incorrect quality comparison | Apply standard 14% moisture and 2% foreign matter basis |
| Black and yellow soybean mismatch | Keep both commodities separate |
| Missing mandi prices | Record missing market days |
| Incorrect mandi adjustments | Display fee, commission, and transportation separately |
| Incorrect MSP reference | Verify official commodity and marketing season |
| Personal information exposure | Use farmer and agent codes in analytical outputs |

## 15. Technology Stack

- Python 3.11+
- DuckDB
- Polars / Pandas
- Parquet
- Pandera / Great Expectations
- Streamlit
- Docker
- Git and GitHub
- GitHub Actions

## 16. Expected Outcome

The expected outcome is a reproducible agricultural procurement analytics pipeline that:

- Processes all twelve monthly purchase files.
- Accounts for all 4,267 original purchase records.
- Maintains clean and validated analytical tables.
- Standardizes quantity, price, and quality measures.
- Separately accounts for mandi fee, agent commission, and transportation.
- Compares gate and mandi purchases on a common quality basis.
- Keeps black soybean separate from yellow soybean.
- Compares eligible yellow soybean purchases against MSP.
- Produces a dashboard, findings report, and data quality note.
- Documents assumptions, corrections, and risks.

## 17. Client Review and Development Status

- **Initial Document Submission:** 23 December 2026.
- **Initial Receipt:** Confirmed by Ritika Jain on 23 December 2026.
- **Client Feedback:** Changes requested to clarify quality adjustments, moisture handling, black soybean treatment, mandi cost components, and row accounting.
- **Mandi Cost Clarification:** Ritika confirmed on 27 December 2026 that the 1.5% mandi fee and ₹15 per quintal agent commission must be included separately.
- **Moisture Clarification:** Ritika confirmed on 27 December 2026 that 14% replaces 10% as the standard moisture basis. Rows above 14% must be flagged.
- **Design Status:** Revised document prepared for client review; approval is pending.
- **First Data Slice:** Written permission to proceed with the first purchase-versus-mandi comparison was received on 23 December 2026.
- **Development Restriction:** No development beyond the first data slice until the client approves the revised design.

All assumptions, client clarifications, unresolved questions, and reasons for decisions will be maintained in `decision_log.md`.

Any further changes will be documented and communicated to the client..