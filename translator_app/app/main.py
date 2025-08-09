from typing import Any, Dict, List, Optional
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from .lt_client import AsyncLibreTranslateClient

app = FastAPI(title="Translator App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="app/templates")


class TranslateRequest(BaseModel):
    q: str = Field(..., description="Text to translate")
    source: str = Field("auto", description="Source language code or 'auto'")
    target: str = Field(..., description="Target language code")
    format: str = Field("text", description="'text' or 'html'")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/languages")
async def get_languages() -> List[Dict[str, Any]]:
    client = AsyncLibreTranslateClient()
    try:
        langs = await client.languages()
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Failed to fetch languages: {exc}") from exc
    return langs


@app.post("/api/translate")
async def translate(req: TranslateRequest) -> Dict[str, Any]:
    client = AsyncLibreTranslateClient()
    try:
        translated = await client.translate(req.q, req.source, req.target, req.format)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Translation failed: {exc}") from exc
    return {"translatedText": translated}