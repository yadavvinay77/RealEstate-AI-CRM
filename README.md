# RealEstate AI CRM

        Real-estate CRM with lead scoring, property matching, follow-up generation, and pipeline insights.

        ## Architecture

        ```mermaid
        flowchart LR
            User["User / API Client"] --> API["FastAPI Service"]
            API --> Engine["Domain Intelligence Engine"]
            Engine --> Router["Capability Router"]
            Engine --> Evidence["Evidence Builder"]
            Engine --> Report["Structured Report"]
        ```

        ## Capabilities

        - `lead_scoring`
- `property_matching`
- `followup_generation`
- `pipeline_analytics`
- `agent_assist`

        ## Quick Start

        ```powershell
        python -m venv .venv
        .\.venv\Scripts\python.exe -m pip install -e ".[dev]"
        .\.venv\Scripts\python.exe -m pytest -q
        .\.venv\Scripts\python.exe -m ruff check .
        .\.venv\Scripts\python.exe -m uvicorn realestate_ai_crm.api:app --reload --port 8103
        ```

        ## API Example

        ```powershell
        Invoke-RestMethod -Method Post http://127.0.0.1:8103/analyze -ContentType "application/json" -Body '{"text":"Lead wants 3BHK in Pune under 90 lakh near metro, urgent follow up"}'
        ```

        ## Portfolio Value

        This project is intentionally small enough to run locally and complete enough to discuss in interviews. It demonstrates domain modeling, typed APIs, deterministic reasoning, explainable results, tests, Docker packaging, and a README-first engineering workflow.
