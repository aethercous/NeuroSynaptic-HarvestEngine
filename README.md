# NeuroSynaptic-HarvestEngine

AI web harvest agent: fetch → extract → LLM-structured JSON.

See [DIRECTIONS.md](DIRECTIONS.md) for setup and API keys.

```bash
pip install -r requirements.txt
cp .env.example .env   # add OPENAI_API_KEY
python -m src.main harvest https://example.com
```
