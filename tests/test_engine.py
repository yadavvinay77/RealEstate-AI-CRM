from realestate_ai_crm.engine import CAPABILITIES, analyze
from realestate_ai_crm.models import AnalyzeRequest


def test_analyze_returns_all_capabilities() -> None:
    response = analyze(AnalyzeRequest(text="Lead wants 3BHK in Pune under 90 lakh near metro, urgent follow up"))

    assert response.project == "RealEstate AI CRM"
    assert len(response.findings) == len(CAPABILITIES)
    assert 0 <= response.overall_score <= 1
    assert response.summary.startswith("Top capability:")
