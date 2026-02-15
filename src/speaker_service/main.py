\"\"\"speaker-service main entry point.\"\"\"
from fastapi import FastAPI

app = FastAPI(title="speaker-service", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "healthy"}
