# Gap and Impact Analysis

## Gap Analysis

| Area | Current state | Target state | Gap | Response |
|---|---|---|---|---|
| Customer identifiers | Different IDs across systems | Governed cross-system identifier | No trusted mapping | Create cross-reference and reject unmapped accounts |
| Usage ingestion | Spreadsheets and scheduled files | Authenticated API and batch endpoint | Sources lack common contract | Introduce versioned payload and transition adapter |
| Validation | Manual checks after receipt | Schema and business-rule validation at ingestion | Rules are undocumented | Catalogue rules and validate with Billing Operations |
| Exceptions | Email and local spreadsheets | Shared queue with status, owner and ageing | No workflow or taxonomy | Define reason codes and operating model |
| Charge calculation | Legacy configuration and specialist knowledge | Versioned, effective-dated price rules | Rule lineage is weak | Trace source contract to charge and invoice line |
| Approval | Separate email evidence | Role-controlled digital approval | Approval triggers differ | Agree approval policy and role matrix |
| Ledger export | Manual upload | Idempotent integration with acknowledgement | No retry control | Add export ID, status and reconciliation |
| Audit | Logs split across systems | End-to-end event history | Records cannot be followed easily | Standardise correlation IDs and audit events |
| Migration | Account moves tracked manually | Effective-dated migration assignment | Duplicate billing risk | Add allocation control and parallel reconciliation |

## Impact Analysis

| Change | People | Process | Technology/Data | Risk and mitigation |
|---|---|---|---|---|
| API usage ingestion | Source owners learn error responses | Errors corrected before billing | New API, schema and idempotency keys | Phased onboarding and contract tests |
| Exception queue | Billing Operations adopts ownership model | Email tracking retired | Workflow states and dashboards | Training plus transition reporting |
| Automated pricing | Commercial rules require formal ownership | Effective dates controlled | Versioned price records | Dual review of migrated rules |
| Digital approval | Finance approvers use role-based queue | Approval evidence becomes mandatory | Access roles and immutable events | Role testing and segregation review |
| Ledger integration | Finance monitors acknowledgements | Reconciliation becomes daily control | Mapping and retry service | Parallel totals and alerting |
| Phased cutover | Teams support two platforms temporarily | Account-level migration gates | Cross-platform reconciliation | Time-box coexistence and exit criteria |

## Solution Assessment

Three approaches were assessed:

1. **Extend legacy platform:** lowest immediate disruption but retains fragile integrations and limited auditability.
2. **Big-bang replacement:** fastest retirement but unacceptable continuity and reconciliation risk.
3. **Phased API-led replacement:** more transition work, but supports account-level control, parallel reconciliation and reversible cutover.

**Selected portfolio recommendation:** phased API-led replacement because it best balances service continuity, traceability and incremental learning.

