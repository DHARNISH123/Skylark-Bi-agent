from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .monday_client import MondayClient
from .routes import get_client, router

settings = get_settings()
app = FastAPI(title="Skylark BI Agent", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
client = MondayClient(settings)
app.dependency_overrides[get_client] = lambda: client
app.include_router(router)

