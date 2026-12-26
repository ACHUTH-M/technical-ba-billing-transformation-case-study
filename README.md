# Billing Transformation — Technical Business Analysis Case Study

**How can a billing team retry a failed submission without charging a customer twice?**

This synthetic UK B2B case study follows a usage event from API intake to invoice approval and ledger reconciliation. It connects the proposed controls to business requirements and planned acceptance tests.

[Process maps](docs/03-process-models.md) · [API contract](docs/api/openapi.yaml) · [UAT plan](docs/09-uat-plan.md) · [Traceability matrix](docs/10-traceability.csv) · [Citation](#citation)

![Four-panel billing dashboard showing July sample usage, expected exception handling, proposed invoice controls and planned UAT coverage](assets/billing-dashboard.gif)

[Static dashboard](assets/billing-dashboard.png) · [Dashboard source](src/render_dashboard.py)

## Walkthrough

1. **Intake.** Three customer records and four July 2026 usage events represent 2,125 GB of data and 830 call minutes. The dashboard keeps the units separate. [Customers](data/customers.csv) · [Usage events](data/usage_events.csv)
2. **Retry.** UAT-003 resubmits `USG-1001` with the same idempotency key. The expected result is the original response without a second charge. Missing fields follow a separate exception path. [Acceptance scenarios](docs/09-uat-plan.md)
3. **Approval.** The future-state diagram allows a direct issue path, while BR-008 requires approval. Finance and the product owner need to agree whether automatic approval satisfies that rule before implementation. [Rules and process map](docs/03-process-models.md)
4. **Traceability.** The matrix links 14 functional and 12 non-functional requirements to 12 distinct planned UAT scenarios. The automated checks validate artefacts and references. [Matrix](docs/10-traceability.csv)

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

## Rebuild the dashboard

The renderer reads the two sample CSVs and the traceability matrix. It writes the animated GIF and static first frame to `assets/`. The exception and approval panels illustrate the proposed workflow.

```shell
python -m pip install Pillow==11.3.0
python src/render_dashboard.py
```

## Portfolio summary

> Created a synthetic billing-transformation Technical BA case study covering BPMN process mapping, functional requirements, user stories, acceptance criteria, OpenAPI data flows, UAT planning and end-to-end traceability; added automated checks to keep requirement and test identifiers consistent.

## Acknowledgements

The [MinerU project](https://github.com/opendatalab/MinerU) inspired the animated README walkthrough. The case study uses [BPMN 2.0](https://www.omg.org/spec/BPMN/2.0.2/) for process modelling and [OpenAPI](https://spec.openapis.org/oas/) for the proposed interface. All sample records come from this repository.

## Citation

See [CITATION.cff](CITATION.cff) for GitHub citation metadata.

```bibtex
@misc{mohan_billing_2026,
  author = {Mohan, Achuth},
  title = {Billing Transformation: Technical Business Analysis Case Study},
  year = {2026},
  url = {https://github.com/ACHUTH-M/technical-ba-billing-transformation-case-study}
}
```


