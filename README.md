# AI Research Analyst

AI Research Analyst is a portfolio-ready backend project for structured market and technical research workflows. It demonstrates how to collect source material through a reusable abstraction, remove duplicates, map analyst claims to evidence, and generate a written brief through a lightweight FastAPI service.

## Highlights
- FastAPI backend with health, source listing, and report execution endpoints
- Modular research workflow covering collection, deduplication, claim linking, and report generation
- Markdown report output suitable for analyst review or downstream publishing
- Containerized local setup with Docker and docker-compose
- Automated tests for repository loading, deduplication, pipeline execution, and API behavior
- Sample dataset and sample report for quick evaluation

## Project Structure
```text
ai-research-analyst/
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── pipeline/
│   ├── services/
│   └── templates/
├── data/sources/
├── reports/sample/
├── tests/
├── .env.example
├── docker-compose.yml
├── Dockerfile
├── Makefile
├── pyproject.toml
└── README.md
```

## Architecture
1. **Source collection** filters a repository-backed dataset using a reusable request model.
2. **Deduplication** removes repeated content using title and publisher heuristics.
3. **Claim linking** builds analyst-facing statements and attaches supporting source IDs.
4. **Report generation** converts structured research output into a markdown brief.
5. **API delivery** exposes the workflow through FastAPI for local tools or future UI layers.

## Quick Start
### Local Python environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
make test
make demo
make run
```

### Docker
```bash
cp .env.example .env
docker compose up --build
```

The API will be available at `http://localhost:8000`.

## API Endpoints
### `GET /health`
Returns service health status.

### `GET /sources`
Returns the currently available source records from the repository.

### `POST /research/run`
Runs the analyst pipeline and writes a markdown report.

Example request:
```json
{
  "collection_name": "llm-platform-brief",
  "query": "enterprise RAG agents evaluation workflow"
}
```

Example response excerpt:
```json
{
  "collection_name": "llm-platform-brief",
  "collected_count": 5,
  "deduplicated_count": 4,
  "markdown_path": "reports/generated/llm-platform-brief.md"
}
```

## Sample Workflow Output
A complete example brief is available in `reports/sample/sample_report.md`.

To generate a fresh brief locally:
```bash
make demo
```

## Testing
```bash
make test
```

## Design Notes
- The current repository implementation uses a local JSON dataset, which keeps the abstraction simple while making it easy to swap in a search API, document store, or crawler later.
- Claim linking intentionally stays deterministic and reviewable for analyst workflows.
- Markdown generation is template-driven so the report structure can evolve without changing orchestration logic.

## Future Extensions
- Connector interfaces for external search providers and vector databases
- Freshness scoring and confidence weighting for claims
- Analyst review queues and approval states
- Export formats for PDF, slides, or knowledge base publishing
