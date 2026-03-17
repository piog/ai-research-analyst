from __future__ import annotations

from app.models.research import ResearchSource


class SourceDeduplicator:
    def deduplicate(self, sources: list[ResearchSource]) -> list[ResearchSource]:
        seen: set[tuple[str, str]] = set()
        deduplicated: list[ResearchSource] = []
        for source in sources:
            key = (source.title.strip().lower(), source.publisher.strip().lower())
            if key in seen:
                continue
            seen.add(key)
            deduplicated.append(source)
        return deduplicated
