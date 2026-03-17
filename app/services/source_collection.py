from __future__ import annotations

from app.models.research import ResearchSource, SourceCollectionRequest
from app.services.source_repository import SourceRepository


class SourceCollector:
    def __init__(self, repository: SourceRepository | None = None) -> None:
        self.repository = repository or SourceRepository()

    def collect(self, request: SourceCollectionRequest) -> list[ResearchSource]:
        sources = self.repository.list_sources()
        query_terms = {term.lower() for term in request.query.split() if term.strip()}

        def matches(source: ResearchSource) -> bool:
            searchable = " ".join(
                [source.title, source.publisher, source.excerpt, " ".join(source.topics)]
            ).lower()
            term_match = any(term in searchable for term in query_terms) if query_terms else True
            id_match = request.source_ids is None or source.source_id in request.source_ids
            return term_match and id_match

        return [source for source in sources if matches(source)]
