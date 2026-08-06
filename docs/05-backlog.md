# Product Backlog

## US-001: Validate incoming usage

As a Billing Operations analyst, I want incoming usage checked automatically so that invalid records are corrected before they affect invoices.

**Acceptance criteria**

- Given a valid usage record, when it is submitted, then it is accepted with an ingestion reference.
- Given a missing mandatory field, when submitted, then it is rejected with a coded reason.
- Given a repeated source event ID, when resubmitted, then no duplicate charge is created.
- Given multiple validation failures, then all applicable reasons are returned together.

## US-002: Manage billing exceptions

As a Billing Operations analyst, I want a prioritised exception queue so that I can assign, correct and track failed records.

**Acceptance criteria**

- Queue displays reason, received time, customer, billing period, owner, priority and status.
- User can assign an exception to an authorised team member.
- Corrected record can be resubmitted without deleting its original audit history.
- Ageing and unresolved high-priority exceptions are visible in reporting.

## US-003: Generate traceable draft invoices

As a Finance controller, I want every draft invoice linked to its contract and usage records so that totals can be explained and reviewed.

**Acceptance criteria**

- Every invoice line links to its pricing rule and source record.
- Invoice generation uses price effective on event date.
- Duplicate invoice generation for the same account and period is prevented.
- Missing price or tax code blocks generation and creates an exception.

## US-004: Control invoice approval

As a Finance approver, I want risky invoices routed for approval so that they cannot be issued without review.

**Acceptance criteria**

- Negative invoices, manual adjustments and unresolved exceptions trigger approval.
- Only authorised users can approve or reject.
- Decision records user, timestamp and reason.
- Rejected invoice returns to controlled correction status.

## US-005: Reconcile finance-ledger exports

As a Finance controller, I want invoice exports reconciled against ledger acknowledgements so that missing or mismatched entries are visible.

**Acceptance criteria**

- Each export contains invoice ID and expected accounting value.
- Reconciliation classifies matched, missing, rejected and value-mismatched entries.
- Retrying a failed export does not create duplicate ledger entries.
- Control report supports period and status filters.

## US-006: Support phased migration

As a Billing Product Owner, I want controlled account allocation between legacy and target platforms so that migration does not duplicate or omit billing.

**Acceptance criteria**

- Each account has one active billing-system assignment per period.
- Migration status records effective date and approver.
- Parallel-run reconciliation compares totals before cutover.
- Failed reconciliation blocks account cutover.

## Definition of Ready

- Business objective and actor identified.
- Acceptance criteria are testable.
- Data and integration dependencies identified.
- Security and operational impacts reviewed.
- Open decisions recorded.

## Definition of Done

- Acceptance criteria demonstrated.
- Automated and manual tests pass.
- Requirement traceability updated.
- Documentation and operational support notes updated.
- Product Owner accepts outcome.

