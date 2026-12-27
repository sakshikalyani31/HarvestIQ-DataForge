# HarvestIQ – Decision Log

This document records project assumptions, client clarifications, technical decisions, unresolved questions, and the reasons behind each decision.

## 1. Client-Confirmed Decisions

### Decision 1: Wet Moisture Values

**Date:** 23 December 2026  
**Status:** Confirmed by client

**Decision:**
- Non-numeric moisture values such as `wet` will be treated as 14%.
- Affected records will be flagged.
- Original moisture values will be preserved.
- The assumed numeric value will be stored separately.

**Reason:** Client instruction to use 14% for wet moisture values while maintaining traceability.

### Decision 2: Black and Yellow Soybean

**Date:** 23 December 2026  
**Status:** Confirmed by client

**Decision:**
- Black soybean (Kali Soya) and yellow soybean will be treated as separate commodities.
- Black soybean will not be compared with yellow soybean mandi prices.
- Black soybean will not be compared with yellow soybean MSP.

**Reason:** Different soybean varieties must not be mixed in market comparisons.

### Decision 3: Agent Commission

**Date:** 23 December 2026  
**Status:** Confirmed by client

**Decision:**

Agent commission will be included at ₹15 per quintal in the mandi landed-cost calculation.

**Reason:** Client-confirmed mandi cost adjustment.

### Decision 4: Blank Market Fields

**Date:** 23 December 2026  
**Status:** Confirmed by client

**Decision:**

When the market field is blank, assign the market named in the corresponding file.

The assigned market and reason will be documented.

**Reason:** Client instruction for handling missing market information.

### Decision 5: Dewas Purchases

**Date:** 23 December 2026  
**Status:** Confirmed by client

**Decision:**

Dewas purchases will be compared against Dewas mandi prices.

**Reason:** Comparisons should use the relevant procurement and market location.

## 2. Mandi Cost Adjustment Decisions

### Decision 6: Separate Mandi Fee and Agent Commission

**Date:** 27 December 2026  
**Status:** Confirmed by Ritika Jain

**Decision:**

Both charges must be included separately in the mandi landed-cost calculation.

1. Mandi fee: 1.5% of mandi value, as specified in the Business Requirements Document.
2. Agent commission: ₹15 per quintal, as confirmed by the client.

**Calculation:**

Mandi Fee per Quintal = Base Mandi Price × 1.5%

Mandi Landed Cost per Quintal =

Base Mandi Price  
+ Mandi Fee  
+ Agent Commission  
+ Transportation Cost

Each component will be stored and displayed separately.

**Reason:** Ritika explicitly confirmed that both charges apply and must be traceable as separate adjustments.

### Decision 7: Transportation Cost

**Status:** BRD-based rule; verify against the original requirements document.

**Decision:**
- Indore: ₹40 per quintal.
- Dewas: ₹60 per quintal.

These values will be applied to their corresponding market locations if confirmed in the supplied BRD.

**Reason:** Transportation must be included when comparing gate and mandi costs.

## 3. Quality Adjustment Decisions

### Decision 8: Standard Quality Basis

**Status:** Based on the Business Requirements Document.

**Decision:**

The proposed standard comparison basis is:
- Moisture: 10%.
- Foreign matter: 2%.

The quality adjustment will be applied before comparing purchase and mandi prices.

The documented BRD rule specifies a 1% weight deduction for every full percentage point above the relevant quality limit.

**Reason:** Purchase and mandi prices must be compared using a consistent quality basis.

### Decision 9: Quality Data Validation

**Status:** Project implementation decision.

**Decision:**
- Preserve original moisture and foreign matter values.
- Flag missing or unclear quality values.
- Apply the 14% assumption only to non-numeric wet moisture values.
- Do not invent foreign matter percentages.
- Flag records when reliable quality adjustment is not possible.

**Reason:** Avoid inaccurate price comparisons and preserve data traceability.

## 4. Data Processing Decisions

### Decision 10: Raw Data Preservation

**Status:** Project implementation decision.

**Decision:**
- Original monthly files will remain unchanged.
- Source filename and source row number will be maintained.
- Cleaning and transformations will be performed on separate processed data.

**Reason:** Maintain auditability and reproducibility.

### Decision 11: Duplicate Handling

**Status:** Project implementation decision.

**Decision:**

Exact duplicate records will be identified and documented before exclusion from analytical outputs.

The original records and duplicate counts will remain traceable.

**Reason:** Prevent duplicate transactions from affecting analytical measures.

### Decision 12: Row-Level Accounting

**Status:** Required project control.

**Decision:**

All rows from the twelve monthly purchase files must be accounted for.

Each row will be classified as:
1. Loaded without correction.
2. Loaded with documented correction.
3. Set aside with a documented reason.

The reconciliation rule is:

Total Input Rows = Loaded Rows + Set-Aside Rows.

Corrected rows are included in loaded rows and will be reported separately.

The reconciliation will be performed for each monthly file and for the complete dataset.

**Reason:** Ensure that no original purchase record is silently lost.

## 5. Unresolved Questions and Assumptions

### Decision 13: Purchase Rate Basis

**Status:** Under investigation.

**Decision:**

The rate basis will be identified from the supplied purchase files and transaction amounts.

No unsupported rate conversion will be applied.

**Reason:** The client has not confirmed a universal rate basis for every record.

### Decision 14: Bag Weight

**Status:** Under investigation.

**Decision:**

Bag weight will be determined from available source information.

No universal bag weight will be assumed without supporting evidence.

**Reason:** The client has not confirmed a standard bag weight.

### Decision 15: Missing Quality Values

**Status:** Requires validation.

**Decision:**

Missing moisture or foreign matter values will be flagged. Only the specifically confirmed wet-moisture rule will be applied automatically.

**Reason:** Avoid introducing unsupported quality assumptions.

### Decision 16: Missing Mandi Prices

**Status:** Project implementation decision.

**Decision:**

If a relevant mandi price is unavailable for a required date, the comparison will be flagged as unavailable rather than using an unsupported substitute.

**Reason:** Maintain the reliability of price comparisons.

## 6. Development and Client Approval Status

**Initial Design Submission:** 23 December 2026.

**Initial Client Receipt:** 23 December 2026.

**First Data Slice Permission:** Written permission received on 23 December 2026.

**Client Change Request:** Received on 27 December 2026.

**Latest Client Clarification:** Both the 1.5% mandi fee and ₹15 per quintal agent commission must be included separately.

**Current Design Status:** Revised design prepared for client review. Formal approval is pending.

**Development Restriction:** Do not proceed beyond the first data slice until the client approves the revised design.

---

## 7. Change History

| Date | Change |
|---|---|
| 23 Dec 2026 | Initial project assumptions and client instructions recorded |
| 23 Dec 2026 | Wet moisture, soybean separation, market assignment, and agent commission decisions recorded |
| 27 Dec 2026 | Separate mandi fee and agent commission clarification recorded |
| 27 Dec 2026 | Quality adjustment and row-accounting documentation updated |

All future assumptions and client clarifications will be added to this document with their dates, status, and reasons.