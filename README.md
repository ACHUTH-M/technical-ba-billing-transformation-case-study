# Billing Transformation Technical Business Analysis Case Study

Synthetic portfolio project showing how a Technical Business Analyst can move a UK B2B subscription-billing process from manual file exchanges to a controlled API-led workflow.

## Purpose

This project demonstrates portfolio-level evidence for:

- requirements elicitation and structured documentation;
- current-state and future-state process mapping;
- user stories, acceptance criteria and use cases;
- gap and impact analysis;
- API, integration and data-flow understanding;
- non-functional requirements;
- UAT planning and requirements traceability;
- risk, assumption and decision management.

All organisations, people, systems and records are fictional. The data is synthetic. This project does not represent professional Business Analyst employment or a production deployment.

## Scenario

Northstar Services Ltd uses a legacy billing platform for UK business subscriptions. Customer data arrives from a CRM, usage arrives in spreadsheets, and approved invoices are manually posted to a finance ledger. Manual hand-offs create duplicate records, late adjustments, weak exception visibility and limited end-to-end traceability.

The proposed target state introduces validated API ingestion, automated charge calculation, an exception work queue, controlled invoice approval, ledger export and an audit trail.

## Repository Map

| Artefact | Evidence demonstrated |
|---|---|
| `docs/01-problem-and-scope.md` | Problem definition, scope, assumptions and success measures |
| `docs/02-stakeholders.md` | Stakeholder analysis and RACI |
| `docs/03-process-models.md` | Current/future processes and business rules |
| `docs/diagrams/billing-transformation.bpmn` | BPMN 2.0 process model |
| `docs/04-requirements.md` | Functional requirements and use cases |
| `docs/05-backlog.md` | User stories and acceptance criteria |
| `docs/06-gap-and-impact-analysis.md` | Gap analysis and change impacts |
| `docs/07-non-functional-requirements.md` | Security, performance, reliability and support requirements |
| `docs/08-solution-and-data-flow.md` | System context, integrations and data lineage |
| `docs/api/openapi.yaml` | OpenAPI contract for core billing interactions |
| `docs/09-uat-plan.md` | UAT approach, scenarios and entry/exit criteria |
| `docs/10-traceability.csv` | Business objective-to-test traceability |
| `docs/11-risks-assumptions-decisions.md` | RAID and decision log |
| `src/validate_artifacts.py` | Automated consistency checks |

## Run Validation

Requires Python 3.11 or later.

```powershell
python src/validate_artifacts.py
python -m unittest discover -s tests -v
```

## Honest CV Wording

> Created a synthetic billing-transformation Technical BA case study covering BPMN process mapping, functional requirements, user stories, acceptance criteria, OpenAPI data flows, UAT planning and end-to-end traceability; added automated checks to keep requirement and test identifiers consistent.

Do not describe this project as client work, professional billing experience, workshop facilitation, production implementation or commercial impact.

