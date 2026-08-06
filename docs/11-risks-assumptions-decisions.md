# Risks, Assumptions, Issues and Decisions

## Risk Register

| ID | Risk | Probability | Impact | Response | Owner |
|---|---|---|---|---|---|
| R-001 | Undocumented legacy pricing rules produce incorrect migrated charges. | High | High | Rule catalogue, sample comparison and dual approval | Product Owner |
| R-002 | Identifier mismatch creates duplicate or orphaned accounts. | High | High | Governed cross-reference, uniqueness controls and exception reporting | Data Owner |
| R-003 | Late usage creates missing or revised invoices. | Medium | High | Cut-off rule, late-usage queue and controlled adjustments | Billing Operations |
| R-004 | Ledger retry creates duplicate accounting entries. | Medium | High | Idempotent export ID and acknowledgement reconciliation | Integration Lead |
| R-005 | Users bypass exception workflow through offline corrections. | Medium | Medium | Restrict correction path and monitor unresolved exceptions | Billing Manager |
| R-006 | Parallel platforms bill the same account. | Medium | High | Effective-dated assignment and migration gate | Programme Manager |
| R-007 | Approval roles conflict with operational responsibilities. | Medium | High | Role matrix and segregation review | Finance Controller |
| R-008 | Integration payload changes break source onboarding. | Medium | Medium | Versioned contract and consumer testing | Integration Lead |

## Issues

No real programme issues exist because this is a synthetic case study. Example issues for analysis:

- I-001: tax-code ownership requires confirmation from Finance.
- I-002: source-event retention period is not yet agreed.
- I-003: legacy system cannot return a real-time ledger export status.

## Decisions

| ID | Decision | Rationale | Consequence |
|---|---|---|---|
| D-001 | Use phased account-level migration. | Limits continuity risk and permits parallel reconciliation. | Temporary coexistence controls required. |
| D-002 | Reject invalid usage before charge calculation. | Prevents known errors from reaching invoice generation. | Exception queue and ownership model required. |
| D-003 | Require idempotency and correlation identifiers. | Supports safe retry and end-to-end traceability. | Source systems must adopt interface contract. |
| D-004 | Keep CRM as customer and contract source of truth. | Avoids conflicting master-data ownership. | Billing platform must not directly amend customer master data. |
| D-005 | Treat NFR values as testable project assumptions. | Enables concrete analysis without claiming production agreement. | Values require stakeholder validation in a real programme. |

## Open Questions

- What exact billing cut-off applies to each product?
- Which adjustment values or types require approval?
- What ledger mapping owns each product and tax code?
- Which customer fields may support users view?
- What availability window is required during billing close?
- What evidence is required for migration and release approval?

