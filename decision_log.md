# HarvestIQ – Decision Log

## 1. Project Status
- Design document submitted to Ritika.
- Design approval is not required.
- Written permission to proceed received.
- First data comparison authorized.

## 2. Open Assumptions

| Assumption | Current Choice | Reason |
|---|---|---|
| Purchase data format | To be verified | Need to identify the available input format. |
| Mandi price source | To be confirmed | A reliable source is needed for comparison. |
| MSP reference data | To be verified | Required to compare procurement prices with MSP. |
| Missing values | To be inspected | Handling depends on the actual missing data. |
| Crop and market names | To be standardized if needed | Consistent names are necessary for comparison. |
| Transportation and mandi fees | To be verified | Needed for comparable price calculations. |

## 3. Client Communication
- Client: Ritika
- Design document received.
- Permission to proceed with first data comparison received.
- Comparison results to be shared for review.

## 4. Next Action
- Inspect available datasets.
- Prepare the first data comparison.
- Record any new assumptions and reasons.
- Share results with Ritika.

## 5. Client Clarifications – 23 December 2026

| No. | Topic | Decision / Assumption | Reason |
|---|---|---|---|
| 1 | Moisture marked as "wet" | Use 14% moisture and flag the affected purchase row. | Confirmed by Ritika because the moisture was not measured numerically. |
| 2 | Black soybean | Keep Kali Soya separate from yellow soybean comparisons. | Confirmed by the client; different soybean categories should not be compared directly. |
| 3 | Agent commission | Add ₹15 per quintal to the landed cost of mandi purchases. | Confirmed by the client. |
| 4 | Blank market field | Treat the market as unknown and flag the record. Do not assign it to Indore or Dewas without supporting evidence. | The client has not specified how blank market fields should be assigned. |
| 5 | Dewas mandi comparison | Compare Dewas purchases with the Dewas modal price. | Confirmed by the client; the local mandi is the appropriate benchmark. |

## 6. Pending clarification

- Handling of blank market records remains an open point.
- Records with unknown markets will be retained and reported separately until their market can be established.
- Any additional assumptions will be documented with their reasons.

### Decision: Blank MARKET Values

- **Issue:** 957 out of 4,267 MSP soybean records have blank MARKET values.
- **Client clarification:** Use the MARKET value from each individual record's own row.
- **Assumption:** Records with blank MARKET values will remain unassigned until further clarification is provided.
- **Reason:** The client confirmed that where the row itself does not provide a market, the market is not decided. Assigning a market without evidence could make the market-wise comparison inaccurate.
- **Action:** Preserve all records and flag blank MARKET values for review. Do not infer markets from filenames or other columns.