from app.models.research import SourceCollectionRequest
from app.pipeline.analyst import AnalystPipeline


if __name__ == "__main__":
    pipeline = AnalystPipeline()
    result = pipeline.run(
        SourceCollectionRequest(
            collection_name="llm-platform-brief",
            query="enterprise RAG agents evaluation workflow",
        )
    )
    print(result.model_dump_json(indent=2))
