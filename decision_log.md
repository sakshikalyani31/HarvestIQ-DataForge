# HarvestIQ – Decision Log

## 1. Project Status

- Design document created and submitted to Ritika.
- Client confirmed receipt of the design document on 24 December 2026.
- Formal design approval has not been provided.
- Client stated that she will review the comparison results once they are ready.
- Open assumptions must continue to be recorded with their reasons.
- The first purchase-versus-mandi comparison is the next project activity.

## 2. Open Assumptions

| Assumption | Current Choice | Reason |
|---|---|---|
| Purchase data format | Inspect and verify source files | Need to understand the available input structure. |
| Mandi price source | Agmarknet / approved public market data | Required for reliable market comparison. |
| MSP reference data | Use the supplied 12 monthly files and verify their contents | Required to compare purchase prices with MSP. |
| Missing values | Preserve and flag missing values | Avoid unsupported assumptions. |
| Crop and market names | Standardize only using documented mapping rules | Consistent names are needed for comparison. |
| RATE basis | Investigate using QTY, UNIT, RATE and AMOUNT | The basis is not specified for every record. |
| Bag weight | Do not assume without supporting evidence | Client has not confirmed the bag weight; BRD states 60 kg. |
| Mandi costs | Apply confirmed commission and investigate cost-rule differences | BRD and client instructions need reconciliation. |

## 3. Client Communication

- Client: Ritika Jain.
- Design document link sent to the client.
- Client confirmed receipt of the link.
- Client stated that she is not providing formal design approval.
- Client will review the comparison results once ready.
- Client instructed us to record every open assumption with its reason.

## 4. Next Actions

- Inspect the available purchase and public market datasets.
- Prepare the first purchase-versus-mandi comparison.
- Keep unresolved records flagged.
- Record every new assumption and its reason.
- Share the comparison results with Ritika for review.

## 5. Client Clarifications – 23 December 2026

| No. | Topic | Decision / Assumption | Reason |
|---|---|---|---|
| 1 | Moisture marked as "wet" | Use 14% moisture and flag the affected purchase row. | Confirmed by Ritika because moisture was not measured numerically. |
| 2 | Black soybean | Keep Kali Soya separate from yellow soybean comparisons. | Confirmed by the client; different soybean categories should not be compared directly. |
| 3 | Agent commission | Include ₹15 per quintal as agent commission in mandi landed cost. | Confirmed by the client. |
| 4 | Blank market field | Leave blank MARKET values unassigned and flag them. | The client clarified that a blank market should not be inferred from unrelated fields. |
| 5 | Dewas mandi comparison | Compare Dewas purchases with the Dewas modal price. | Confirmed by the client; use the corresponding local mandi benchmark. |

## 6. Decision: Blank MARKET Values

**Date:** 24 December 2026

- **Issue:** 957 out of 4,267 MSP soybean records have blank MARKET values.
- **Client clarification:** Use the MARKET value available in each individual record. If the field is blank, the market remains unassigned.
- **Decision:** Records with blank MARKET values will remain unassigned and flagged.
- **Reason:** Assigning a market without supporting evidence could make market-wise comparisons inaccurate.
- **Action:** Preserve all records. Do not infer markets from filenames, villages or unrelated columns.

## 7. Decision: RATE Basis and Effective Unit Price

**Client clarification received:** 24 December 2026

1. **RATE basis:** The RATE basis is not specified for every record. Examine the relationship between QTY, RATE, AMOUNT and UNIT in the source records. Document each interpretation as an assumption until supported by evidence.

2. **Bag weight:** The client has not confirmed the weight of one bag. The BRD specifies 60 kg per bag, but the client has stated that the bag weight is not decided from her knowledge. Do not silently apply a conversion without recording this discrepancy.

3. **Effective unit price:** Where the RATE basis is unclear, calculate the effective price as `AMOUNT / QTY`, following the client's instruction. Interpret the result according to the recorded UNIT.

**Reason:** These decisions help maintain price consistency and avoid unsupported unit conversions.

**Action:** Preserve original RATE and AMOUNT values, investigate unusual records and document unresolved cases before comparison.

## 8. Decision: RATE and AMOUNT Analysis

**Date:** 24 December 2026

**Observation:**
- Total MSP records analyzed: 4,267.
- Records with UNIT = Qtl: 3,100.
- Records with UNIT = Kg: 417.
- Records with UNIT = Bag: 750.
- Unusual RATE-to-AMOUNT ratio records identified: 149.

**Observed patterns:**
- Qtl records commonly show ratios around 1 or 100.
- Kg records commonly show ratios around 0.01 or 1.
- Bag records commonly show ratios around 0.60 or 60.

**Unusual records by market:**
- Dewas mandi: 45.
- Indore mandi: 33.
- Plant gate: 33.
- Blank market: 27.
- Other markets: 11.

**Assumptions and decisions:**
1. RATE basis will be investigated using QTY, UNIT, RATE and AMOUNT patterns.
2. Bag weight will not be assumed without resolving the BRD/client discrepancy.
3. Where RATE basis is unclear, effective price will be calculated as AMOUNT / QTY, as instructed by the client.
4. Original RATE and AMOUNT values will be preserved.
5. All 149 unusual records will be flagged for review, not deleted.

**Reason:** Different calculation patterns exist across units and transaction types. Applying a single conversion rule without verification could produce misleading comparisons.

**Next action:** Investigate unusual records and verify the rate interpretation before price comparison.

## 9. Decision: Transaction Type and Market Analysis

**Date:** 24 December 2026

**Analysis of 4,267 MSP records:**

Purchase transaction types:
- Kharidi: 1,328 records.
- PUR: 1,290 records.
- Purchase: 1,278 records.
- Total: 3,896 records.

Sales transaction types:
- Sale: 112 records.
- Oil Sale: 137 records.
- Meal Sale: 122 records.
- Total: 371 records.

**Purchase records by market:**
- Dewas mandi: 971.
- Indore mandi: 996.
- Plant gate: 972.
- Blank market: 957.

**Current interpretation:**
- Dewas mandi and Indore mandi records are candidates for mandi purchase analysis.
- Plant gate records will be kept separate.
- Blank market records will remain unassigned and flagged.
- Sales transaction types will be kept separate from purchase analysis.

**Reason:** Different transaction types and market labels represent different transaction contexts. Combining them without checking could produce misleading comparisons.

**Open question:** Confirm whether Kharidi, PUR and Purchase should all be treated as equivalent purchase transaction types.

**Action:** Preserve original records and use separate categories during the initial analysis.

## 10. Pending Cost and Unit Clarifications

1. **Mandi charges:** The BRD specifies a mandi fee of 1.5% of value, while Ritika confirmed agent commission of ₹15 per quintal in landed cost. Whether these are separate charges or whether one replaces the other remains unresolved.

2. **Transportation:** The BRD specifies ₹40 per quintal from Indore and ₹60 per quintal from Dewas. These values will be retained as BRD rules unless clarified.

3. **Bag weight:** The BRD specifies 60 kg per bag, while the client has not confirmed the bag weight. This discrepancy must be documented before applying the conversion.

**Action:** Keep these items visible in the decision log and avoid silently combining conflicting rules.

## 11. Client Response – Design Document

**Date:** 24 December 2026

**Client:** Ritika Jain

**Update:**
- The client confirmed receipt of the `design.md` link.
- The client stated that she is not providing formal design approval because she is not the person responsible for judging it.
- The client will review the comparison results once they are ready.
- The client instructed us to continue recording every open assumption along with its reason in the decision log.

**Decision / Action:**
- Formal design approval has not been granted.
- Preserve all unresolved assumptions and document their reasons.
- Prepare the purchase-versus-mandi comparison for client review.
- Do not describe the design as formally approved.