from __future__ import annotations

from datetime import UTC, datetime

from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    text: str
    metadata: dict[str, str] = Field(default_factory=dict)


class Finding(BaseModel):
    capability: str
    score: float
    evidence: list[str] = Field(default_factory=list)
    recommendation: str


class AnalyzeResponse(BaseModel):
    project: str
    domain: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    summary: str
    findings: list[Finding]
    overall_score: float
