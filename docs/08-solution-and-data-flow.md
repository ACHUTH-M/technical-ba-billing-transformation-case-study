# Solution and Data Flow

## System Context

```mermaid
flowchart TB
    CRM[CRM] -->|Customers, contracts| INT[Integration service]
    METER[Usage source] -->|Usage events| INT
    INT -->|Validated records| BILL[Billing platform]
    INT -->|Rejected records| EXC[Exception service]
    EXC -->|Corrected record| INT
    BILL -->|Approval tasks| APP[Approval service]
    APP -->|Decision| BILL
    BILL -->|Issued invoice entries| LEDGER[Finance ledger]
    LEDGER -->|Acknowledgement| RECON[Reconciliation service]
    BILL --> RECON
    RECON --> REPORT[Control reporting]
    SUPPORT[Customer support] -->|Read-only search| BILL
```

## Data Ownership

| Data | System of record | Key identifier | Consumers |
|---|---|---|---|
| Customer | CRM | accountId | Billing, support |
| Contract and pricing | CRM/contract service | contractId + effective date | Billing |
| Usage event | Usage source | sourceSystem + sourceEventId | Integration, billing |
| Billing exception | Exception service | exceptionId | Billing Operations |
| Invoice | Billing platform | invoiceId | Finance, support |
| Ledger acknowledgement | Finance ledger | exportId | Reconciliation |
| Audit event | Platform audit service | eventId + correlationId | Controls, support |

## Integration Principles

- Version API contracts and document breaking changes.
- Require idempotency keys for create operations.
- Return stable error codes alongside readable explanations.
- Use correlation IDs across ingestion, billing, approval and ledger export.
- Reject invalid records before charge calculation.
- Separate transient technical failures from business-rule exceptions.
- Retry technical failures with bounded backoff; route exhausted retries for support.
- Preserve original records and append correction events.

## Sequence: Usage to Ledger

```mermaid
sequenceDiagram
    participant U as Usage Source
    participant I as Integration Service
    participant B as Billing Platform
    participant A as Approver
    participant F as Finance Ledger
    U->>I: POST usage events + idempotency key
    I->>I: Validate schema and rules
    I->>B: Store accepted usage
    B->>B: Calculate charges and draft invoice
    alt Approval required
        B->>A: Create approval task
        A->>B: Approve with reason
    end
    B->>F: POST accounting export
    F-->>B: Acknowledge export
    B->>B: Reconcile invoice and acknowledgement
```

## Non-Functional Influence on Design

- Idempotency addresses duplicate messages and safe retry.
- Role-based access separates correction, approval and support access.
- Correlation IDs enable end-to-end support and audit analysis.
- Structured error responses enable exception routing without raw-log access.
- Versioned interfaces reduce migration risk while legacy and target systems coexist.

