from pathlib import Path

from app.models.research import SourceCollectionRequest
from app.pipeline.analyst import AnalystPipeline
from app.services.deduplication import SourceDeduplicator
from app.services.source_repository import SourceRepository


def test_repository_loads_sample_sources() -> None:
    repository = SourceRepository()
    sources = repository.list_sources()
    assert len(sources) == 5
    assert sources[0].source_id == "src-openai-rag-evals"


def test_deduplicator_removes_republished_entries() -> None:
    repository = SourceRepository()
    deduplicator = SourceDeduplicator()
    sources = repository.list_sources()
    deduplicated = deduplicator.deduplicate(sources)
    assert len(deduplicated) == 4


def test_pipeline_generates_markdown_report(tmp_path: Path) -> None:
    from app.core import config

    config.settings.report_output_dir = tmp_path
    pipeline = AnalystPipeline()
    result = pipeline.run(
        SourceCollectionRequest(
            collection_name="test-brief",
            query="enterprise RAG agents evaluation workflow",
        )
    )
    assert result.collected_count == 5
    assert result.deduplicated_count == 4
    assert Path(result.markdown_path).exists()
    assert result.report.claims[0].evidence_source_ids
