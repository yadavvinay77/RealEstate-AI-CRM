from __future__ import annotations

from fastapi import FastAPI

from .engine import CAPABILITIES, DOMAIN, PROJECT, analyze
from .models import AnalyzeRequest, AnalyzeResponse

app = FastAPI(title=PROJECT, version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy", "project": PROJECT}


@app.get("/capabilities")
def capabilities() -> dict[str, object]:
    return {"project": PROJECT, "domain": DOMAIN, "capabilities": CAPABILITIES}


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze_text(request: AnalyzeRequest) -> AnalyzeResponse:
    return analyze(request)
