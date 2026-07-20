# Directions — NeuroSynaptic-HarvestEngine

## What this is
An AI-powered web harvest agent. It fetches a URL, extracts clean text, then uses an LLM to structure facts, entities, and a summary.

## Setup
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env`
4. Set `OPENAI_API_KEY` in `.env` (get one at https://platform.openai.com/api-keys)

## Run
```bash
python -m src.main harvest https://example.com
python -m src.main harvest https://example.com --out output/result.json
```

## API keys
| Variable | Required | Where to get it |
|----------|----------|-----------------|
| OPENAI_API_KEY | Yes | https://platform.openai.com/api-keys |
| OPENAI_MODEL | No | default: gpt-4o-mini |

## Notes
- Respect robots.txt and site ToS. This tool is for educational / permitted scraping only.
- Never commit your `.env` file.
