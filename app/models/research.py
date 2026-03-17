from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class ResearchSource(BaseModel):
    source_id: str
    title: str
    url: str
    publisher: str
    published_on: date
    excerpt: str
    topics: list[str] = Field(default_factory=list)


class SourceCollectionRequest(BaseModel):
    collection_name: str = Field(default="market-scan")
    query: str
    source_ids: list[str] | None = None


class Claim(BaseModel):
    claim_id: str
    statement: str
    status: Literal["supported", "mixed", "needs-review"]
    evidence_source_ids: list[str] = Field(default_factory=list)
    rationale: str


class ResearchReport(BaseModel):
    report_id: str
    title: str
    query: str
    created_on: date
    executive_summary: str
    key_findings: list[str]
    risks: list[str]
    opportunities: list[str]
    claims: list[Claim]
    sources: list[ResearchSource]


class PipelineResult(BaseModel):
    collection_name: str
    query: str
    collected_count: int
    deduplicated_count: int
    report: ResearchReport
    markdown_path: str
