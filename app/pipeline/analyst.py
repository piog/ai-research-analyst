from __future__ import annotations

from pathlib import Path

from app.core.config import settings
from app.models.research import PipelineResult, SourceCollectionRequest
from app.services.claim_linker import ClaimLinker
from app.services.deduplication import SourceDeduplicator
from app.services.report_generator import ReportGenerator
from app.services.source_collection import SourceCollector


class AnalystPipeline:
    def __init__(
        self,
        collector: SourceCollector | None = None,
        deduplicator: SourceDeduplicator | None = None,
        claim_linker: ClaimLinker | None = None,
        report_generator: ReportGenerator | None = None,
    ) -> None:
        self.collector = collector or SourceCollector()
        self.deduplicator = deduplicator or SourceDeduplicator()
        self.claim_linker = claim_linker or ClaimLinker()
        self.report_generator = report_generator or ReportGenerator()

    def run(self, request: SourceCollectionRequest) -> PipelineResult:
        collected = self.collector.collect(request)
        deduplicated = self.deduplicator.deduplicate(collected)
        claims = self.claim_linker.build_claims(request.query, deduplicated)
        report = self.report_generator.build_report(request.query, claims, deduplicated)
        safe_name = request.collection_name.replace(" ", "-").lower()
        output_path = Path(settings.report_output_dir) / f"{safe_name}.md"
        markdown_path = self.report_generator.render_markdown(report, output_path)
        return PipelineResult(
            collection_name=request.collection_name,
            query=request.query,
            collected_count=len(collected),
            deduplicated_count=len(deduplicated),
            report=report,
            markdown_path=str(markdown_path),
        )
