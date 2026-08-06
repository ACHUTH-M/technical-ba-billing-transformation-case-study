# Stakeholder Analysis

## Stakeholder Map

| Stakeholder | Interest | Decisions and contribution | Engagement |
|---|---|---|---|
| Billing Product Owner | Product scope and value | Prioritises backlog; accepts requirements | Weekly refinement and decision review |
| Billing Operations | Accurate, timely billing | Explains current process; validates future workflow | Discovery sessions and UAT |
| Finance Controller | Ledger accuracy and control | Approves reconciliation and accounting rules | Fortnightly control review |
| Commercial Operations | Contract interpretation | Clarifies pricing, discounts and effective dates | Requirement review by exception |
| Customer Service | Customer-facing invoice queries | Defines searchable invoice information | Playback and UAT |
| Integration Lead | Reliable interfaces | Defines API and integration constraints | Technical refinement |
| Engineering and Test | Buildability and testability | Estimates stories; challenges ambiguity | Sprint ceremonies |
| Information Security | Security and access control | Reviews authentication, logging and retention | NFR review |
| Billing Platform Vendor | Product configuration | Confirms platform capability and limitations | Design workshops |

## RACI

| Deliverable | Product Owner | Billing Ops | Finance | Integration | Engineering/Test | Security |
|---|---|---|---|---|---|---|
| Business requirements | A | R | C | C | C | I |
| Process models | A | R | C | C | I | I |
| API contract | C | C | I | A/R | C | C |
| Non-functional requirements | A | C | C | R | C | R |
| UAT scenarios | A | R | R | C | C | I |
| Release decision | A | C | C | C | R | C |

R = Responsible, A = Accountable, C = Consulted, I = Informed.

## Workshop Plan

This is a proposed portfolio facilitation plan, not evidence of a workshop actually delivered.

1. Current-state discovery: systems, actors, hand-offs, exceptions and controls.
2. Billing-rule clarification: contract dates, usage cut-off, tax code and adjustments.
3. Future-state design: automation boundaries, exception ownership and approvals.
4. Integration review: identifiers, API payloads, failures, retries and reconciliation.
5. UAT preparation: critical journeys, expected outcomes and test-data ownership.

