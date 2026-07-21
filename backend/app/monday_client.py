import asyncio
import time
from dataclasses import dataclass
from typing import Any

import httpx

from .config import Settings

MONDAY_URL = "https://api.monday.com/v2"
BOARD_QUERY = """
query ($board_ids: [ID!], $cursor: String) {
  boards(ids: $board_ids) {
    id
    name
    columns { id title type }
    items_page(limit: 500, cursor: $cursor) {
      cursor
      items { id name created_at updated_at column_values { id text value type column { title } } }
    }
  }
}
"""


class MondayError(RuntimeError):
    pass


@dataclass
class CachedBoards:
    data: list[dict[str, Any]]
    expires_at: float


class MondayClient:
    def __init__(self, settings: Settings):
        self.settings = settings
        self._cache: CachedBoards | None = None
        self._lock = asyncio.Lock()

    async def get_boards(self, force_refresh: bool = False) -> tuple[list[dict[str, Any]], bool]:
        async with self._lock:
            if self._cache and self._cache.expires_at > time.monotonic() and not force_refresh:
                return self._cache.data, True
            if not self.settings.monday_api_token or self.settings.monday_api_token == "YOUR_MONDAY_TOKEN":
                raise MondayError("MONDAY_API_TOKEN is not configured. Add a valid token to backend/.env or your host environment.")
            boards = await self._fetch_all_boards()
            self._cache = CachedBoards(boards, time.monotonic() + self.settings.monday_cache_seconds)
            return boards, False

    async def _fetch_all_boards(self) -> list[dict[str, Any]]:
        headers = {"Authorization": self.settings.monday_api_token, "Content-Type": "application/json"}
        board_ids = [str(self.settings.deals_board_id), str(self.settings.work_order_board_id)]
        try:
            async with httpx.AsyncClient(timeout=30) as client:
                response = await client.post(MONDAY_URL, headers=headers, json={"query": BOARD_QUERY, "variables": {"board_ids": board_ids, "cursor": None}})
                response.raise_for_status()
        except httpx.HTTPError as exc:
            raise MondayError(f"Could not reach Monday.com: {exc}") from exc
        payload = response.json()
        if payload.get("errors"):
            raise MondayError("Monday.com returned an error: " + "; ".join(error.get("message", "Unknown error") for error in payload["errors"]))
        boards = payload.get("data", {}).get("boards", [])
        # The sample data fits one page. Raise a clear error rather than silently omit data if pagination is needed.
        for board in boards:
            if board.get("items_page", {}).get("cursor"):
                raise MondayError("This board has more than 500 items. Add pagination before using it for complete reporting.")
        return boards

