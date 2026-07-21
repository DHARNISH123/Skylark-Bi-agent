from fastapi import APIRouter, Depends, HTTPException

from .ai_agent import AIError, answer_question
from .business_engine import build_context, compute_metrics
from .cleaner import clean_boards
from .config import Settings, get_settings
from .models import BoardSummary, ChatRequest, ChatResponse, RefreshResponse
from .monday_client import MondayClient, MondayError

router = APIRouter()


def get_client(settings: Settings = Depends(get_settings)) -> MondayClient:
    # main.py overrides this dependency with a process-wide cached client.
    return MondayClient(settings)


async def load_data(client: MondayClient, force_refresh: bool = False):
    raw_boards, cached = await client.get_boards(force_refresh)
    boards = clean_boards(raw_boards)
    metrics, notes = compute_metrics(boards)
    return boards, metrics, notes, cached


@router.get("/health")
async def health(settings: Settings = Depends(get_settings)):
    return {"status": "ok", "monday_configured": bool(settings.monday_api_token), "gemini_configured": bool(settings.gemini_api_key)}


@router.get("/boards", response_model=list[BoardSummary])
async def boards(client: MondayClient = Depends(get_client)):
    try:
        data, _, _, _ = await load_data(client)
        return [BoardSummary(id=board["id"], name=board["name"], item_count=len(board["rows"])) for board in data]
    except MondayError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@router.get("/refresh", response_model=RefreshResponse)
async def refresh(client: MondayClient = Depends(get_client)):
    try:
        data, _, _, _ = await load_data(client, force_refresh=True)
        return RefreshResponse(refreshed=True, boards=[BoardSummary(id=b["id"], name=b["name"], item_count=len(b["rows"])) for b in data])
    except MondayError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, settings: Settings = Depends(get_settings), client: MondayClient = Depends(get_client)):
    try:
        data, metrics, notes, cached = await load_data(client)
        answer = await answer_question(settings, request.question, build_context(data, metrics, notes))
        return ChatResponse(answer=answer, metrics=metrics, data_quality_notes=notes, cached=cached)
    except MondayError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except AIError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
