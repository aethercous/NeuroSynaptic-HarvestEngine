from __future__ import annotations

import json
from openai import OpenAI

from .config import OPENAI_API_KEY, OPENAI_MODEL


SYSTEM = """You are NeuroSynaptic HarvestEngine, an extraction agent.
Given page title and text, return STRICT JSON with keys:
summary (string), entities (list of {name, type}), key_facts (list of strings), topics (list of strings).
No markdown, JSON only."""


def structure_page(title: str, text: str) -> dict:
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is missing. See DIRECTIONS.md")
    client = OpenAI(api_key=OPENAI_API_KEY)
    user = f"TITLE: {title}\n\nTEXT:\n{text[:12000]}"
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": user},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    return json.loads(resp.choices[0].message.content or "{}")
