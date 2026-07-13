from __future__ import annotations

import argparse
import json

from .engine import analyze
from .models import AnalyzeRequest


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a local portfolio analysis.")
    parser.add_argument("text")
    args = parser.parse_args()
    response = analyze(AnalyzeRequest(text=args.text))
    print(json.dumps(response.model_dump(), indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
