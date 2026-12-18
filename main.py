from fastapi import FastAPI, HTTPException, Query
from huggingface_hub import hf_hub_download
file_path = hf_hub_download(
    repo_id="Huy3736dt/Number-to-info",
    filename="Hi-Tek_Part_000.json",
    repo_type="dataset"
)
app = FastAPI(
    title="Public Data API",
    description="Demo API for authorized, non-sensitive public records.",
    version="1.0.1",
)

# Harmless demo data only. Replace only with records you are authorized to publish.
RECORDS = {
    "demo-001": {
        "record_id": "demo-001",
        "name": "Example public record",
        "category": "Example",
    }
}

@app.get("/")
def home():
    return {
        "status": "online",
        "service": "Public Data API",
        "docs": "/docs",
        "message": "FastAPI is running on Vercel",
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/lookup/{record_id}")
def lookup(record_id: str):
    record = RECORDS.get(record_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

@app.get("/search")
def search(
    q: str = Query(min_length=2, max_length=60),
    limit: int = Query(default=10, ge=1, le=25),
):
    needle = q.casefold()
    matches = [
        record for record in RECORDS.values()
        if needle in record["name"].casefold()
        or needle in record["category"].casefold()
    ][:limit]
    return {"count": len(matches), "results": matches}
