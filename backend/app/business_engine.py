from collections import Counter
from datetime import date
from typing import Any


def _find_field(row: dict[str, Any], words: tuple[str, ...], suffix: str = "") -> Any:
    for key, value in row["fields"].items():
        lowered = key.lower()
        if key.endswith(suffix) and any(word in lowered for word in words):
            return value
    return None


def compute_metrics(boards: list[dict[str, Any]]) -> tuple[dict[str, Any], list[str]]:
    metrics: dict[str, Any] = {
        "boards": {}, "total_items": 0, "pipeline_value": 0.0,
        "work_order_value": 0.0, "highest_value_deals": [],
        "revenue_by_sector": {}, "delayed_work_orders": 0,
        "pending_billing": None, "stage_breakdown": {}, "priority_breakdown": {},
    }
    notes: list[str] = []
    today = date.today().isoformat()
    for board in boards:
        rows = board["rows"]
        metrics["boards"][board["name"]] = len(rows)
        metrics["total_items"] += len(rows)
        is_deals = "deal" in board["name"].lower()
        is_work_order = "work" in board["name"].lower() or "order" in board["name"].lower()
        stage_counts: Counter[str] = Counter()
        priority_counts: Counter[str] = Counter()
        for row in rows:
            value = _find_field(row, ("deal value", "value", "amount", "revenue"), "__number")
            sector = _find_field(row, ("sector", "industry", "vertical"))
            stage = str(_find_field(row, ("deal stage", "stage")) or "").strip()
            priority = str(_find_field(row, ("priority",)) or "").strip()
            close_date = _find_field(row, ("closing date", "close date", "due", "deadline", "delivery", "target"), "__date")
            if stage:
                stage_counts[stage] += 1
            if priority:
                priority_counts[priority] += 1
            if value is not None:
                if is_deals:
                    metrics["pipeline_value"] += value
                    metrics["highest_value_deals"].append({"name": row["name"], "value": value, "board": board["name"]})
                if is_work_order:
                    metrics["work_order_value"] += value
                if sector and is_work_order:
                    metrics["revenue_by_sector"][sector.title()] = metrics["revenue_by_sector"].get(sector.title(), 0) + value
            if is_work_order and close_date and close_date < today and not any(word in stage.lower() for word in ("done", "complete", "paid", "closed")):
                metrics["delayed_work_orders"] += 1
        metrics["stage_breakdown"][board["name"]] = dict(stage_counts)
        metrics["priority_breakdown"][board["name"]] = dict(priority_counts)
    metrics["pipeline_value"] = round(metrics["pipeline_value"], 2)
    metrics["work_order_value"] = round(metrics["work_order_value"], 2)
    metrics["highest_value_deals"] = sorted(metrics["highest_value_deals"], key=lambda item: item["value"], reverse=True)[:5]
    if not any(item["value"] for item in metrics["highest_value_deals"]):
        notes.append("No numeric value-like column was found; pipeline totals and revenue-by-sector may be unavailable.")
    notes.append("The configured boards do not contain a billing or collection-status column, so pending billing and collection status cannot be calculated.")
    if metrics["total_items"] == 0:
        notes.append("The selected boards contain no items.")
    return metrics, notes


def build_context(boards: list[dict[str, Any]], metrics: dict[str, Any], notes: list[str]) -> dict[str, Any]:
    # Keep context bounded so large Monday boards do not exceed model limits.
    compact_boards = []
    for board in boards:
        compact_boards.append({"board": board["name"], "rows": [{"name": row["name"], "fields": {k: v for k, v in row["fields"].items() if not k.endswith("__number") and not k.endswith("__date")}} for row in board["rows"][:200]]})
    return {"metrics": metrics, "data_quality_notes": notes, "boards": compact_boards}
