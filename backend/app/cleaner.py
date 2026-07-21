import json
import re
from datetime import date, datetime
from typing import Any

EMPTY = {"", "-", "n/a", "na", "null", "none", "undefined"}


def normalize_text(value: Any) -> str | None:
    if value is None:
        return None
    text = re.sub(r"\s+", " ", str(value)).strip()
    return None if text.lower() in EMPTY else text


def normalize_number(value: Any) -> float | None:
    text = normalize_text(value)
    if not text:
        return None
    cleaned = re.sub(r"[^0-9.\-]", "", text.replace(",", ""))
    try:
        return float(cleaned) if cleaned not in {"", "-", "."} else None
    except ValueError:
        return None


def normalize_date(value: Any) -> str | None:
    text = normalize_text(value)
    if not text:
        return None
    for parser in (datetime.fromisoformat, lambda v: datetime.strptime(v, "%Y-%m-%d"), lambda v: datetime.strptime(v, "%d/%m/%Y")):
        try:
            return parser(text.replace("Z", "+00:00")).date().isoformat()
        except (ValueError, TypeError):
            pass
    return None


def _value_text(column: dict[str, Any]) -> Any:
    text = column.get("text")
    if text:
        return text
    try:
        decoded = json.loads(column.get("value") or "null")
        if isinstance(decoded, dict):
            return decoded.get("date") or decoded.get("text") or decoded.get("label") or decoded.get("value")
    except json.JSONDecodeError:
        pass
    return None


def clean_boards(boards: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cleaned: list[dict[str, Any]] = []
    for board in boards:
        rows = []
        for item in board.get("items_page", {}).get("items", []):
            fields: dict[str, Any] = {}
            for column in item.get("column_values", []):
                key = normalize_text(column.get("column", {}).get("title")) or column.get("id", "field")
                raw = _value_text(column)
                fields[key] = normalize_text(raw)
                fields[f"{key}__number"] = normalize_number(raw)
                fields[f"{key}__date"] = normalize_date(raw)
            rows.append({"id": item["id"], "name": normalize_text(item.get("name")) or "Untitled", "created_at": normalize_date(item.get("created_at")), "updated_at": normalize_date(item.get("updated_at")), "fields": fields})
        cleaned.append({"id": str(board["id"]), "name": board.get("name", "Untitled board"), "rows": rows})
    return cleaned

