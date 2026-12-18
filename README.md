# Public Data API

Minimal FastAPI starter for Vercel's zero-configuration FastAPI deployment.

## Required root files
- `main.py`
- `requirements.txt`

Do not add a catch-all rewrite in `vercel.json` for this layout.
Do not add an `api/index.py` wrapper for this layout.

## Routes
- `/` API status
- `/health` health check
- `/docs` interactive API documentation
- `/lookup/demo-001` harmless demo record
- `/search?q=Example` demo search

This starter uses only harmless sample data. It does not ingest or expose private phone-number-linked personal information. A 100–500 GB dataset cannot be bundled into a Vercel deployment; separately provisioned storage and an indexed data service would be needed for suitable authorized, non-sensitive data.
