# User Acceptance Testing Plan

## Purpose

Confirm that the future billing workflow supports accurate, controlled and traceable billing using representative synthetic data.

## Roles

- Billing Operations: executes ingestion, exception and invoice scenarios.
- Finance Controller: validates pricing, approval, export and reconciliation outcomes.
- Product Owner: accepts results and manages residual risk.
- Test Lead: controls evidence, defects and retesting.
- Technical teams: investigate defects without changing expected outcomes unilaterally.

## Entry Criteria

- Requirements and business rules approved for testing.
- Test environment and synthetic test data available.
- Interfaces pass component and integration testing.
- User roles configured and reviewed.
- Critical defects from earlier test phases resolved.

## Test Scenarios

| ID | Scenario | Expected outcome | Priority |
|---|---|---|---|
| UAT-001 | Submit valid customer, contract and usage data | Records accepted; one traceable draft invoice generated | Critical |
| UAT-002 | Submit usage missing mandatory fields | Record rejected with all applicable coded reasons | Critical |
| UAT-003 | Resubmit same source event and idempotency key | Original result returned; no duplicate charge created | Critical |
| UAT-004 | Correct and resubmit an exception | Original history retained; corrected record progresses | High |
| UAT-005 | Price changes during billing period | Charge uses price effective on event date | Critical |
| UAT-006 | Generate invoice with manual adjustment | Invoice enters approval queue and cannot issue early | Critical |
| UAT-007 | Reject then correct an invoice | Reason recorded; corrected version remains traceable | High |
| UAT-008 | Export invoice and receive ledger acknowledgement | Invoice and accounting value reconcile | Critical |
| UAT-009 | Ledger rejects or changes expected value | Control report classifies mismatch and supports retry | Critical |
| UAT-010 | User attempts unauthorised approval | Access denied and audit event recorded | Critical |
| UAT-011 | Migrate account after successful parallel reconciliation | One active system assignment created for effective period | Critical |
| UAT-012 | Search exception and invoice status | Authorised support user sees current status without edit access | Medium |

## Example Detailed Test: UAT-003

**Given** source event `USG-1001` was accepted under idempotency key `BATCH-2026-07-001`  
**When** the same payload and key are submitted again  
**Then** the API returns the original ingestion result  
**And** no additional usage record, charge or invoice line is created  
**And** the retry is visible in technical monitoring without creating a business exception.

## Exit Criteria

- All Critical scenarios pass.
- At least 95% of High and Medium scenarios pass or have accepted workarounds.
- No unresolved defect can produce duplicate, omitted or unapproved billing.
- Finance signs off reconciliation outcomes.
- Product Owner accepts documented residual risks.
- Traceability matrix links every Must requirement to test evidence.

## Defect Fields

Defect ID, requirement ID, UAT scenario, severity, observed result, expected result, evidence link, owner, status, retest result and decision.

