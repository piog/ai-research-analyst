from __future__ import annotations

import json
from pathlib import Path

from app.models.research import ResearchSource


class SourceRepository:
    def __init__(self, source_file: Path | None = None) -> None:
        base_dir = Path(__file__).resolve().parents[2]
        self.source_file = source_file or base_dir / "data" / "sources" / "sample_sources.json"

    def list_sources(self) -> list[ResearchSource]:
        payload = json.loads(self.source_file.read_text(encoding="utf-8"))
        return [ResearchSource.model_validate(item) for item in payload]
