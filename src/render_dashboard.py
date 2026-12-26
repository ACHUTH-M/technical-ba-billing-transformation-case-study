"""Create a visual walkthrough of the synthetic billing case study."""

import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
NAVY, BLUE, INK, MUTED = "#112641", "#006D73", "#183449", "#456178"


def read_rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def summary():
    customers = read_rows("data/customers.csv")
    events = read_rows("data/usage_events.csv")
    links = read_rows("docs/10-traceability.csv")
    units = Counter()
    for event in events:
        units[event["unit"]] += Decimal(event["quantity"])
    return {
        "accounts": len(customers),
        "events": len(events),
        "units": units,
        "requirements": Counter(row["requirement_id"].split("-")[0] for row in links),
        "tests": len({row["uat_id"] for row in links}),
        "example": events[0]["source_event_id"],
    }


def font(size, bold=False):
    for name in ("arialbd.ttf", "DejaVuSans-Bold.ttf") if bold else ("arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def frame(page, title, subtitle, rows, note):
    image = Image.new("RGB", (1200, 660), "#F2F6F8")
    draw = ImageDraw.Draw(image)

    def text(x, y, value, size=24, colour=INK, bold=False, anchor="lt"):
        face = font(size, bold)
        box = draw.textbbox((x, y), value, font=face, anchor=anchor)
        if box[0] < 0 or box[2] > image.width:
            raise ValueError(f"Text overflows the dashboard: {value}")
        draw.text((x, y), value, font=face, fill=colour, anchor=anchor)

    draw.rectangle((0, 0, 1200, 86), NAVY)
    text(44, 27, "Northstar   /   Billing controls", 30, "white", True)
    text(1155, 31, f"SYNTHETIC CASE STUDY      {page} / 4", 20, "white", anchor="rt")
    text(44, 124, title, 40, NAVY, True)
    text(44, 185, subtitle, 24, MUTED)
    for index, (label, value, detail) in enumerate(rows):
        y = 243 + 108 * index
        draw.rectangle((44, y, 1156, y + 94), "white")
        draw.rectangle((44, y, 50, y + 94), BLUE)
        text(75, y + 18, label, 24, INK, True)
        text(75, y + 55, detail, 21, MUTED)
        text(1124, y + 29, value, 32, BLUE, True, "rt")
    text(44, 602, note, 22, NAVY, True)
    return image


def walkthrough():
    data = summary()
    units = data["units"]
    counts = data["requirements"]
    return [
        frame(
            1,
            "July usage intake",
            "What arrived for the July 2026 billing cycle?",
            [
                (
                    "Customer records",
                    f"{data['accounts']:,}",
                    "Account and contract references from the CRM sample",
                ),
                (
                    "Usage events",
                    f"{data['events']:,}",
                    "Meter readings linked to customer accounts",
                ),
                (
                    "Service quantities",
                    f"{units['GB']:,} GB   /   {units['MINUTE']:,} min",
                    "Data and calls use separate units",
                ),
            ],
            "Next step   /   Validate the source records before calculating charges.",
        ),
        frame(
            2,
            "Exception handling",
            "Illustrative test inputs and expected responses",
            [
                (
                    "Retry an accepted event",
                    "Return original result",
                    f"UAT-003   /   Resend {data['example']} with the same idempotency key",
                ),
                (
                    "Omit a mandatory field",
                    "Reject and explain",
                    "UAT-002   /   Return the applicable reason codes",
                ),
                (
                    "Correct the record",
                    "Retain history",
                    "UAT-004   /   Resubmit the corrected version for validation",
                ),
            ],
            "Control   /   A retry must never create a second charge.",
        ),
        frame(
            3,
            "Invoice and ledger controls",
            "Proposed workflow for Billing Operations and Finance",
            [
                (
                    "Calculate the charge",
                    "Effective price",
                    "Use the contract price on the usage date",
                ),
                (
                    "Review the draft",
                    "Approval gate",
                    "Check manual adjustments, negative totals and unresolved exceptions",
                ),
                (
                    "Reconcile the export",
                    "Ledger check",
                    "Match the issued invoice to its finance posting",
                ),
            ],
            "Decision   /   Resolve the approval rule before implementing the issue step.",
        ),
        frame(
            4,
            "Requirements traceability",
            "What does the acceptance plan cover?",
            [
                (
                    "Functional requirements",
                    str(counts["FR"]),
                    "Mapped to user stories, use cases and acceptance scenarios",
                ),
                (
                    "Non-functional requirements",
                    str(counts["NFR"]),
                    "Includes reliability, security and support controls",
                ),
                (
                    "Distinct UAT scenarios",
                    str(data["tests"]),
                    "Counted once per scenario ID across the traceability matrix",
                ),
            ],
            "Scope   /   These are planned tests. No operational billing results are shown.",
        ),
    ]


if __name__ == "__main__":
    images = walkthrough()
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    images[0].save(assets / "billing-dashboard.png")
    images[0].save(
        assets / "billing-dashboard.gif",
        save_all=True,
        append_images=images[1:],
        duration=4800,
        loop=0,
        optimize=True,
        disposal=2,
    )
