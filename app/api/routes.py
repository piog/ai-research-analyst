from fastapi import APIRouter

from app.models.research import PipelineResult, SourceCollectionRequest
from app.pipeline.analyst import AnalystPipeline
from app.services.source_repository import SourceRepository

router = APIRouter()
pipeline = AnalystPipeline()
repository = SourceRepository()


@router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/sources")
def list_sources() -> list[dict]:
    return [source.model_dump(mode="json") for source in repository.list_sources()]


@router.post("/research/run", response_model=PipelineResult)
def run_research(request: SourceCollectionRequest) -> PipelineResult:
    return pipeline.run(request)
