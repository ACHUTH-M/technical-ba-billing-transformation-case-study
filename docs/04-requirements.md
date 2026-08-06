# Functional Requirements and Use Cases

## Functional Requirements

| ID | Requirement | Priority | Acceptance measure |
|---|---|---|---|
| FR-001 | System shall receive customer and contract records through an authenticated interface. | Must | Valid records create or update one account and preserve source ID. |
| FR-002 | System shall receive usage records individually or in batches. | Must | Accepted records return a unique ingestion reference. |
| FR-003 | System shall validate schema, mandatory fields, identifiers, dates, units and duplicate source events. | Must | Invalid records are rejected before charge calculation with coded reasons. |
| FR-004 | System shall place rejected records in an exception queue with reason, owner, priority and status. | Must | Users can filter, assign, correct and resubmit exceptions. |
| FR-005 | System shall calculate charges using contract prices effective on each usage date. | Must | Calculated amount matches approved test examples. |
| FR-006 | System shall generate a draft invoice for each eligible account and billing period. | Must | Duplicate draft generation is prevented. |
| FR-007 | System shall route invoices meeting BR-007 conditions for approval. | Must | Invoice cannot be issued before recorded approval. |
| FR-008 | System shall issue approved invoices and preserve immutable invoice versions. | Must | Issued invoice has unique number, timestamp and status. |
| FR-009 | System shall export issued invoice accounting entries to the finance ledger. | Must | Export contains agreed account mapping and source invoice reference. |
| FR-010 | System shall reconcile issued invoices against ledger acknowledgements. | Must | Missing, rejected and value-mismatched entries appear on control report. |
| FR-011 | System shall provide operational reporting for volumes, exceptions, ageing and reconciliation. | Should | Authorised users can filter by period, status and customer. |
| FR-012 | System shall record an audit event for creation, correction, approval, issue and export. | Must | Audit event identifies actor/system, action, timestamp and record version. |
| FR-013 | System shall support controlled coexistence between legacy and target platforms. | Must | Each account has one active billing-system assignment per period. |
| FR-014 | System shall expose invoice and exception status to authorised support users. | Should | Search returns current status without edit capability. |

## Use Case UC-001: Process Usage into Draft Invoice

**Primary actor:** Billing platform  
**Supporting actors:** Usage source, CRM, Billing Operations  
**Trigger:** Usage batch submitted for an open billing period

### Preconditions

- Customer and contract records exist and are active.
- Contract has an effective price and supplied tax code.
- Billing period is open.

### Main Flow

1. Usage source submits records with an idempotency key.
2. Platform validates schema and business rules.
3. Platform stores valid records and returns ingestion references.
4. Platform retrieves the price effective on each event date.
5. Platform calculates charges and groups them by account and billing period.
6. Platform generates one draft invoice.
7. Platform records source-to-charge and charge-to-invoice links.

### Alternative Flows

- A1: Invalid record is rejected to exception queue with coded reasons.
- A2: Duplicate source event returns the original ingestion reference and creates no second charge.
- A3: Missing effective price blocks draft generation and raises a high-priority exception.
- A4: Late usage is held or deferred according to BR-002.

### Postconditions

- Draft invoice is traceable to all accepted source records.
- Rejected records remain visible with an owner and status.

## Use Case UC-002: Approve and Issue Invoice

1. Platform evaluates approval rules.
2. Invoice requiring approval enters an approval queue.
3. Authorised approver reviews totals, adjustments and exceptions.
4. Approver approves or rejects with a reason.
5. Approved invoice is issued and exported to ledger.
6. Ledger acknowledgement is reconciled and reported.

