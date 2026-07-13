from __future__ import annotations

import re

from .models import AnalyzeRequest, AnalyzeResponse, Finding

PROJECT = "RealEstate AI CRM"
DOMAIN = "real estate CRM"
CAPABILITIES = ['lead_scoring', 'property_matching', 'followup_generation', 'pipeline_analytics', 'agent_assist']
RULES = {'lead_scoring': ['urgent', 'budget', 'ready', 'hot lead'], 'property_matching': ['bhk', 'villa', 'apartment', 'near'], 'followup_generation': ['follow up', 'call', 'email', 'whatsapp'], 'pipeline_analytics': ['pipeline', 'stage', 'conversion'], 'agent_assist': ['client', 'lead', 'buyer']}


def _evidence(text: str, keywords: list[str]) -> list[str]:
    lowered = text.lower()
    hits = [keyword for keyword in keywords if keyword.lower() in lowered]
    numbers = re.findall(r"\b\d+(?:\.\d+)?\b", text)
    return hits + [f"numeric_signal:{value}" for value in numbers[:2]]


def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    findings: list[Finding] = []
    for capability in CAPABILITIES:
        evidence = _evidence(request.text, RULES[capability])
        score = min(1.0, 0.25 + (0.2 * len(evidence)))
        recommendation = (
            f"Prioritize {capability} workflow." if evidence else f"Collect more context for {capability}."
        )
        findings.append(
            Finding(
                capability=capability,
                score=round(score, 2),
                evidence=evidence,
                recommendation=recommendation,
            )
        )

    overall = round(sum(item.score for item in findings) / len(findings), 2)
    top = max(findings, key=lambda item: item.score)
    return AnalyzeResponse(
        project=PROJECT,
        domain=DOMAIN,
        summary=f"Top capability: {top.capability} with score {top.score}.",
        findings=findings,
        overall_score=overall,
    )
