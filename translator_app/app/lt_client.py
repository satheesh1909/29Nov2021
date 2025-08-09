from typing import Any, Dict, List, Optional
import httpx

from .config import LT_API_URL, REQUEST_TIMEOUT_SECONDS


class LibreTranslateClient:
    def __init__(self, base_url: str = LT_API_URL, timeout_seconds: float = REQUEST_TIMEOUT_SECONDS) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = httpx.Timeout(timeout_seconds)

    def translate(self, text: str, source: str, target: str, text_format: str = "text") -> str:
        url = f"{self.base_url}/translate"
        payload: Dict[str, Any] = {"q": text, "source": source, "target": target, "format": text_format}
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(url, json=payload)
            resp.raise_for_status()
            data = resp.json()
            return data.get("translatedText", "")

    def languages(self) -> List[Dict[str, str]]:
        url = f"{self.base_url}/languages"
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.get(url)
            resp.raise_for_status()
            return resp.json()


class AsyncLibreTranslateClient:
    def __init__(self, base_url: str = LT_API_URL, timeout_seconds: float = REQUEST_TIMEOUT_SECONDS) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = httpx.Timeout(timeout_seconds)

    async def translate(self, text: str, source: str, target: str, text_format: str = "text") -> str:
        url = f"{self.base_url}/translate"
        payload: Dict[str, Any] = {"q": text, "source": source, "target": target, "format": text_format}
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.post(url, json=payload)
            resp.raise_for_status()
            data = resp.json()
            return data.get("translatedText", "")

    async def languages(self) -> List[Dict[str, str]]:
        url = f"{self.base_url}/languages"
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            return resp.json()