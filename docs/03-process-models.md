# Process Models and Business Rules

## Current State

```mermaid
flowchart LR
    CRM[CRM export] --> BOPS[Billing Operations]
    USAGE[Usage spreadsheets] --> BOPS
    BOPS --> VALIDATE[Manual validation]
    VALIDATE -->|Error| EMAIL[Email correction loop]
    EMAIL --> VALIDATE
    VALIDATE -->|Valid| LEGACY[Legacy billing platform]
    LEGACY --> REVIEW[Manual invoice review]
    REVIEW --> ISSUE[Issue invoice]
    ISSUE --> LEDGER[Manual ledger upload]
    LEDGER --> RECON[Spreadsheet reconciliation]
```

### Current-State Problems

- Different identifiers require manual matching.
- Errors are managed through email without shared ownership or status.
- File-level failures are difficult to isolate and retry.
- Approval evidence is separate from invoice records.
- Reconciliation occurs after invoice issue and ledger upload.

## Future State

```mermaid
flowchart LR
    CRM[CRM] -->|Customer and contract API| GATEWAY[Integration service]
    USAGE[Usage source] -->|Usage API| GATEWAY
    GATEWAY --> VALIDATE[Schema and business-rule validation]
    VALIDATE -->|Invalid| QUEUE[Exception queue]
    QUEUE -->|Correct and resubmit| VALIDATE
    VALIDATE -->|Valid| BILLING[Billing engine]
    BILLING --> DRAFT[Draft invoice]
    DRAFT -->|Approval required| APPROVE[Controlled approval]
    DRAFT -->|No approval required| ISSUE[Issue invoice]
    APPROVE --> ISSUE
    ISSUE -->|Ledger API| FINANCE[Finance ledger]
    FINANCE --> RECON[Automated reconciliation]
    RECON --> DASH[Control dashboard]
```

The executable BPMN 2.0 XML model is in `diagrams/billing-transformation.bpmn`.

## Business Rules

- BR-001: one invoice is permitted per account, contract and billing period unless an approved adjustment creates a linked credit or rebill.
- BR-002: usage received after the billing cut-off is held for review or moved to the next period according to contract rules.
- BR-003: a usage record must include account ID, service ID, event date, quantity, unit and source event ID.
- BR-004: each source event ID must be unique within its source system.
- BR-005: charge calculation uses the contract price effective on the usage event date.
- BR-006: tax treatment uses the tax code supplied by Finance; the billing platform must not infer tax advice.
- BR-007: invoices containing negative totals, manual adjustments or unresolved exceptions require approval.
- BR-008: only approved invoices can be issued and exported to the finance ledger.
- BR-009: corrections retain the original record and create a versioned audit event.
- BR-010: failed integration messages can be retried without creating duplicate records.

