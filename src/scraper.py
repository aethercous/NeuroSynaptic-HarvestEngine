from __future__ import annotations

import httpx
from bs4 import BeautifulSoup

from .config import USER_AGENT


def fetch_html(url: str, timeout: float = 30.0) -> str:
    headers = {"User-Agent": USER_AGENT}
    with httpx.Client(follow_redirects=True, timeout=timeout, headers=headers) as client:
        resp = client.get(url)
        resp.raise_for_status()
        return resp.text


def extract_text(html: str) -> dict:
    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "noscript", "nav", "footer", "header"]):
        tag.decompose()
    title = (soup.title.string or "").strip() if soup.title else ""
    paragraphs = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    paragraphs = [p for p in paragraphs if len(p) > 40]
    text = "\n\n".join(paragraphs[:40])
    return {"title": title, "text": text, "paragraph_count": len(paragraphs)}
