from __future__ import annotations

import csv
import re
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

REQUIRED_FILES = (
    ROOT / "README.md",
    DOCS / "01-problem-and-scope.md",
    DOCS / "02-stakeholders.md",
    DOCS / "03-process-models.md",
    DOCS / "04-requirements.md",
    DOCS / "05-backlog.md",
    DOCS / "06-gap-and-impact-analysis.md",
    DOCS / "07-non-functional-requirements.md",
    DOCS / "08-solution-and-data-flow.md",
    DOCS / "09-uat-plan.md",
    DOCS / "10-traceability.csv",
    DOCS / "11-risks-assumptions-decisions.md",
    DOCS / "api" / "openapi.yaml",
    DOCS / "diagrams" / "billing-transformation.bpmn",
    ROOT / "data" / "customers.csv",
    ROOT / "data" / "usage_events.csv",
)

TRACEABILITY_COLUMNS = {
    "objective_id",
    "requirement_id",
    "story_id",
    "use_case_id",
    "uat_id",
    "status",
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def ids_in(path: Path, prefix: str) -> set[str]:
    return set(re.findall(rf"\b{re.escape(prefix)}-\d{{3}}\b", read_text(path)))


def load_traceability() -> list[dict[str, str]]:
    with (DOCS / "10-traceability.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_required_files() -> None:
    missing = [str(path.relative_to(ROOT)) for path in REQUIRED_FILES if not path.exists()]
    if missing:
        raise AssertionError(f"Missing required files: {', '.join(missing)}")


def validate_traceability() -> None:
    rows = load_traceability()
    if not rows:
        raise AssertionError("Traceability matrix is empty")
    if set(rows[0]) != TRACEABILITY_COLUMNS:
        raise AssertionError("Traceability columns do not match expected schema")

    known = {
        "objective_id": ids_in(DOCS / "01-problem-and-scope.md", "OBJ"),
        "requirement_id": ids_in(DOCS / "04-requirements.md", "FR")
        | ids_in(DOCS / "07-non-functional-requirements.md", "NFR"),
        "story_id": ids_in(DOCS / "05-backlog.md", "US"),
        "use_case_id": ids_in(DOCS / "04-requirements.md", "UC"),
        "uat_id": ids_in(DOCS / "09-uat-plan.md", "UAT"),
    }

    seen_rows: set[tuple[str, ...]] = set()
    for line_number, row in enumerate(rows, start=2):
        row_key = tuple(row[column] for column in sorted(TRACEABILITY_COLUMNS))
        if row_key in seen_rows:
            raise AssertionError(f"Duplicate traceability row at line {line_number}")
        seen_rows.add(row_key)

        for column, valid_ids in known.items():
            value = row[column]
            if value and value not in valid_ids:
                raise AssertionError(
                    f"Unknown {column} {value!r} at traceability line {line_number}"
                )
        if row["status"] not in {"covered", "partial", "planned", "blocked"}:
            raise AssertionError(f"Invalid status at traceability line {line_number}")

    traced_requirements = {row["requirement_id"] for row in rows}
    untraced = known["requirement_id"] - traced_requirements
    if untraced:
        raise AssertionError(f"Untraced requirements: {', '.join(sorted(untraced))}")


def validate_bpmn() -> None:
    path = DOCS / "diagrams" / "billing-transformation.bpmn"
    root = ET.parse(path).getroot()
    namespace = {"bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL"}
    process = root.find("bpmn:process", namespace)
    if process is None:
        raise AssertionError("BPMN process element is missing")

    element_ids = {element.attrib["id"] for element in process if "id" in element.attrib}
    flows = process.findall("bpmn:sequenceFlow", namespace)
    if not flows:
        raise AssertionError("BPMN process has no sequence flows")
    for flow in flows:
        for attribute in ("sourceRef", "targetRef"):
            reference = flow.attrib.get(attribute)
            if reference not in element_ids:
                raise AssertionError(
                    f"BPMN flow {flow.attrib.get('id')} has unknown {attribute} {reference}"
                )


def validate_sample_data() -> None:
    with (ROOT / "data" / "customers.csv").open(encoding="utf-8", newline="") as handle:
        customers = list(csv.DictReader(handle))
    with (ROOT / "data" / "usage_events.csv").open(encoding="utf-8", newline="") as handle:
        usage = list(csv.DictReader(handle))

    account_ids = [row["account_id"] for row in customers]
    if len(account_ids) != len(set(account_ids)):
        raise AssertionError("Customer account IDs must be unique")

    event_ids = [row["source_event_id"] for row in usage]
    if len(event_ids) != len(set(event_ids)):
        raise AssertionError("Usage source event IDs must be unique")

    unknown_accounts = {row["account_id"] for row in usage} - set(account_ids)
    if unknown_accounts:
        raise AssertionError(f"Usage contains unknown accounts: {sorted(unknown_accounts)}")
    if any(float(row["quantity"]) < 0 for row in usage):
        raise AssertionError("Usage quantity cannot be negative")


def validate_openapi_contract() -> None:
    contract = read_text(DOCS / "api" / "openapi.yaml")
    required_tokens = (
        "openapi: 3.0.3",
        "/customers:",
        "/usage-events:",
        "/exceptions/{exceptionId}:",
        "/invoices/{invoiceId}:",
        "Idempotency-Key",
        "X-Correlation-ID",
    )
    missing = [token for token in required_tokens if token not in contract]
    if missing:
        raise AssertionError(f"OpenAPI contract missing: {', '.join(missing)}")


def validate_content_quality() -> None:
    text_files = [
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and path.suffix.lower() in {".md", ".csv", ".yaml", ".bpmn", ".py", ".toml"}
        and "src" not in path.parts
        and "tests" not in path.parts
    ]
    combined = "\n".join(read_text(path) for path in text_files)
    for token in ("[2pt]", "[4pt]", "TODO", "TBD"):
        if token in combined:
            raise AssertionError(f"Unresolved formatting or placeholder token: {token}")
    if "synthetic" not in read_text(ROOT / "README.md").lower():
        raise AssertionError("README must disclose synthetic project scope")


def run_all_checks() -> list[str]:
    checks = (
        validate_required_files,
        validate_traceability,
        validate_bpmn,
        validate_sample_data,
        validate_openapi_contract,
        validate_content_quality,
    )
    passed: list[str] = []
    for check in checks:
        check()
        passed.append(check.__name__)
    return passed


if __name__ == "__main__":
    results = run_all_checks()
    for result in results:
        print(f"PASS: {result}")
    print(f"PASS: {len(results)} project validation checks")
