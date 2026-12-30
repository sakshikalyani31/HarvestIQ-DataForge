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
- Black soybean records will be reported separately.

**Reason:** Different soybean commodities must not be mixed in market comparisons.

### Decision 3: Agent Commission

**Date:** 27 December 2026  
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

1. Mandi fee: 1.5% of mandi value.
2. Agent commission: ₹15 per quintal.

**Calculation:**

Mandi Fee per Quintal = Base Mandi Price × 1.5%

Mandi Landed Cost per Quintal =

Base Mandi Price  
+ Mandi Fee per Quintal  
+ Agent Commission per Quintal  
+ Transportation Cost per Quintal

Each component will be stored and displayed separately.

**Reason:** Ritika explicitly confirmed that both charges apply and must be traceable as separate adjustments.

### Decision 7: Transportation Cost

**Status:** Confirmed BRD-based rule

**Decision:**
- Indore: ₹40 per quintal.
- Dewas: ₹60 per quintal.

Transportation will be included as a separate line in the mandi landed-cost calculation for the corresponding market.

**Reason:** The Business Requirements Document specifies the transportation rates for Indore and Dewas.

## 3. Quality Adjustment Decisions

### Decision 8: Standard Quality Basis

**Date:** 27 December 2026  
**Status:** Confirmed by Ritika Jain

**Decision:**

The confirmed standard comparison basis is:
- Moisture: 14%.
- Foreign matter: 2%.

The 14% moisture basis replaces the previous 10% basis.

Rows with recorded moisture above 14% will be flagged.

The documented quality rule specifies a 1% weight deduction for every full percentage point above the relevant standard quality limit.

**Calculation:**

Moisture deduction percentage = Full percentage points above 14% moisture.

Foreign matter deduction percentage = Full percentage points above 2% foreign matter.

Total quality deduction percentage = Moisture deduction percentage + Foreign matter deduction percentage.

Adjusted Quantity = Original Quantity × (1 − Total Quality Deduction Percentage / 100).

**Reason:** Ritika explicitly confirmed the revised 14% moisture basis for comparison and adjustment.

### Decision 9: Quality Data Validation

**Status:** Project implementation decision

**Decision:**
- Preserve original moisture and foreign matter values.
- Flag missing or unclear quality values.
- Apply the 14% assumption only to non-numeric `wet` moisture values.
- Flag moisture values above 14%.
- Do not invent foreign matter percentages.
- Flag records when reliable quality adjustment is not possible.

**Reason:** Avoid inaccurate price comparisons and preserve data traceability.

## 4. Data Processing Decisions

### Decision 10: Raw Data Preservation

**Status:** Project implementation decision

**Decision:**
- Original monthly files will remain unchanged.
- Source filename and source row number will be maintained.
- Cleaning and transformations will be performed on separate processed data.

**Reason:** Maintain auditability and reproducibility.

### Decision 11: Duplicate Handling

**Status:** Project implementation decision

**Decision:**

Exact duplicate records will be identified and documented before exclusion from analytical outputs.

The original records and duplicate counts will remain traceable.

**Reason:** Prevent duplicate transactions from affecting analytical measures.

### Decision 12: Row-Level Accounting

**Status:** Required project control

**Decision:**

All rows from the twelve monthly purchase files must be accounted for.

Each row will be classified into one of three categories:

1. Loaded without correction.
2. Loaded with documented correction.
3. Set aside with a documented reason.

**Reconciliation rule:**

Total Input Rows = Loaded Rows + Set-Aside Rows.

Loaded Rows include both records loaded without correction and records loaded with correction.

Corrected rows, duplicate rows, and invalid rows will also be reported separately where applicable, without double-counting them in the reconciliation total.

The reconciliation will be performed for each monthly file and for the complete dataset.

No record will be silently deleted.

**Reason:** Ensure that no original purchase record is silently lost.

## 5. Confirmed Quantity and Rate Rules

### Decision 13: Purchase Rate Basis

**Status:** Confirmed BRD-based rule

**Decision:**
- A rate below 100 is treated as a per-kg rate.
- A rate of 100 or above is treated as a per-quintal rate.
- Validate calculated values against available transaction amounts.
- Flag records that cannot be interpreted reliably.

**Reason:** The Business Requirements Document specifies this rate interpretation rule.

### Decision 14: Bag Weight

**Status:** Confirmed BRD-based rule

**Decision:**

One bag is treated as 60 kg, equivalent to 0.6 quintal.

**Reason:** The Business Requirements Document specifies the bag-weight conversion rule.

## 6. Unresolved Questions and Assumptions

### Decision 15: Missing Quality Values

**Status:** Requires validation

**Decision:**

Missing moisture or foreign matter values will be flagged. Only the specifically confirmed wet-moisture rule will be applied automatically.

No unsupported quality values will be assigned.

**Reason:** Avoid introducing unsupported quality assumptions.

### Decision 16: Missing Mandi Prices

**Status:** Project implementation decision

**Decision:**

If a relevant mandi price is unavailable for a required date, the comparison will be flagged as unavailable rather than using an unsupported substitute.

**Reason:** Maintain the reliability of price comparisons.

### Decision 17: Transport or Quality Information Not Covered by Confirmed Rules

**Status:** Open only where source information or client clarification is insufficient

**Decision:**

Any transport or quality detail not covered by the confirmed BRD rules or written client clarifications will be recorded as unresolved.

No unsupported transport or quality value will be calculated or assumed.

**Reason:** Ensure that comparisons use only documented and confirmed business rules.

## ## 7. Development and Client Approval Status

**Initial Design Submission:** 23 December 2026.

**Initial Client Receipt:** 23 December 2026.

**First Data Slice Permission:** Written permission received on 23 December 2026.

**Client Change Request:** Received on 27 December 2026.

**Mandi Cost Clarification:** Ritika confirmed that the 1.5% mandi fee and ₹15 per quintal agent commission must be included as separate cost lines.

**Moisture Clarification:** On 27 December 2026, Ritika confirmed that 14% replaces 10% as the standard moisture basis and rows above 14% must be flagged.

**Revised Design Approval:** Ritika approved the revised design on 27 December 2026, based on the four points confirmed in the project summary.

**Current Development Status:** Continue with the first data slice only.

**Development Restriction:** Do not proceed beyond the first data slice until Ritika confirms the next step.

**Open Assumptions:** Any unresolved transport or quality assumptions must be recorded in `decision_log.md`. Do not use unresolved assumptions in calculations.

All assumptions, client clarifications, unresolved questions, and reasons for decisions will be maintained in this `decision_log.md`.

Any further changes will be documented and communicated to the client.

## 8. Change History

| Date | Change |
|---|---|
| 23 Dec 2026 | Initial project assumptions and client instructions recorded |
| 23 Dec 2026 | Wet moisture, soybean separation, market assignment, and agent commission decisions recorded |
| 27 Dec 2026 | Separate mandi fee and agent commission clarification recorded |
| 27 Dec 2026 | Standard moisture basis updated from 10% to 14% following client confirmation |
| 27 Dec 2026 | Transportation, bag weight, and rate basis documented using BRD rules |
| 27 Dec 2026 | Quality adjustment and row-accounting decisions updated |

All future assumptions and client clarifications will be added to this document with their dates, status, and reasons.

### Agent Commission Clarification – 30 December 2026

**Client confirmation:** Ritika Jain confirmed that agent commission must remain included in the landed-cost comparison.

- Commission rate: ₹15 per quintal.
- Cost classification: Variable cost.
- Treatment: Included in landed-cost calculations.
- Presentation: Shown as a separate adjustment line.
- Reason: Agent commission is charged per quintal, so the total commission varies with the quantity purchased. Therefore, it is a variable cost, not a fixed cost.

**Final decision:** Agent commission will not be removed from the landed-cost comparison. It will remain a separate, transparent adjustment line.