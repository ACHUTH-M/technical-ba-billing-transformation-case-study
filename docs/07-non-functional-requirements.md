# Non-Functional Requirements

Values below are synthetic project targets for discussion and validation, not production commitments.

| ID | Category | Requirement | Verification |
|---|---|---|---|
| NFR-001 | Performance | Process a batch of 10,000 usage records within 15 minutes under agreed test conditions. | Performance test with representative payloads |
| NFR-002 | Availability | Billing ingestion and exception services achieve 99.5% monthly availability excluding planned maintenance. | Service monitoring report |
| NFR-003 | Security | All external interfaces use authenticated access and encryption in transit. | Security review and negative-access tests |
| NFR-004 | Access control | Users receive least-privilege roles; invoice approval is separated from correction where configured. | Role matrix and access tests |
| NFR-005 | Auditability | Material record changes capture actor/system, timestamp, action, previous version and correlation ID. | Audit-event inspection |
| NFR-006 | Reliability | Retried customer, usage and ledger messages do not create duplicate business records. | Idempotency and retry tests |
| NFR-007 | Recoverability | Recovery targets are RPO 24 hours and RTO 4 hours for this case-study design. | Recovery exercise |
| NFR-008 | Observability | Failed ingestion, exception ageing and ledger mismatch thresholds generate actionable alerts. | Alert simulation |
| NFR-009 | Maintainability | API and business-rule versions are documented and backward compatibility is assessed before release. | Design and release review |
| NFR-010 | Privacy | Logs and non-production test data exclude unnecessary personal information. | Data review and log sampling |
| NFR-011 | Usability | Billing Operations can identify rejection reason and next action without consulting raw logs. | Task-based UAT |
| NFR-012 | Supportability | Runbooks define ownership, retry steps, escalation paths and reconciliation controls. | Operational-readiness review |

