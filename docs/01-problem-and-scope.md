# Problem, Scope and Outcomes

## Problem Statement

Northstar Services Ltd bills UK business customers for fixed subscriptions and measured usage. Its legacy process depends on spreadsheets, scheduled file transfers and manual reconciliation. Customer identifiers differ between CRM, billing and finance systems. Invalid usage records are corrected through email, while billing exceptions have no shared status or owner.

This creates four problems:

1. Billing teams spend time finding and correcting preventable data errors.
2. Late or duplicated usage can produce inaccurate draft invoices.
3. Finance cannot easily trace a ledger entry to its source records and approval.
4. Process knowledge depends on individuals rather than controlled documentation.

## Objectives

- OBJ-001: improve invoice accuracy through automated validation and reconciliation.
- OBJ-002: make every invoice traceable to customer, contract, usage and approval records.
- OBJ-003: reduce manual hand-offs through API-led data exchange.
- OBJ-004: give Billing Operations a visible, prioritised exception queue.
- OBJ-005: maintain service continuity during migration from the legacy platform.

## In Scope

- UK B2B subscription and usage billing.
- Customer and contract ingestion from CRM.
- Usage ingestion, validation and exception management.
- Charge calculation and draft invoice generation.
- Approval, invoice issue and finance-ledger export.
- Reconciliation reporting and audit events.
- Coexistence controls during phased migration.

## Out of Scope

- Payment collection and debt recovery.
- Consumer billing.
- Contract negotiation.
- Tax advice or country-specific tax calculation beyond supplied tax codes.
- Selection or procurement of a named commercial billing platform.
- Production deployment.

## Assumptions

- ASM-001: CRM remains source of truth for customer and contract data.
- ASM-002: source systems expose stable identifiers or an agreed cross-reference.
- ASM-003: Finance supplies approved tax codes and chart-of-account mappings.
- ASM-004: the legacy platform remains available during phased migration.
- ASM-005: all sample data and volumes are synthetic project assumptions.

## Success Measures

- 100% of issued invoices have linked source and approval records.
- 100% of rejected input records have a reason, owner and status.
- No duplicate invoice for the same account and billing period.
- Reconciliation identifies all differences between issued invoices and ledger exports.
- Critical UAT scenarios pass before release approval.

