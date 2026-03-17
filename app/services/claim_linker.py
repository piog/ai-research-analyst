from __future__ import annotations

from app.models.research import Claim, ResearchSource


class ClaimLinker:
    def build_claims(self, query: str, sources: list[ResearchSource]) -> list[Claim]:
        lower_query = query.lower()
        claims: list[Claim] = []

        if "rag" in lower_query or "retrieval" in lower_query:
            supporting = [source.source_id for source in sources if "rag" in {topic.lower() for topic in source.topics}]
            claims.append(
                Claim(
                    claim_id="claim-rag-grounding",
                    statement="Production RAG systems are shifting from basic retrieval to evaluation-driven grounding and orchestration.",
                    status="supported" if supporting else "needs-review",
                    evidence_source_ids=supporting,
                    rationale="Multiple sources discuss retrieval quality, orchestration, and evaluation as deployment priorities.",
                )
            )

        if "agent" in lower_query:
            supporting = [source.source_id for source in sources if "agents" in {topic.lower() for topic in source.topics}]
            claims.append(
                Claim(
                    claim_id="claim-agent-operations",
                    statement="Teams adopting AI agents are prioritizing scoped workflows, auditability, and escalation boundaries over open-ended autonomy.",
                    status="supported" if supporting else "needs-review",
                    evidence_source_ids=supporting,
                    rationale="The strongest operational signal across sources is disciplined workflow design rather than unconstrained autonomy.",
                )
            )

        if not claims:
            fallback_ids = [source.source_id for source in sources[:3]]
            claims.append(
                Claim(
                    claim_id="claim-market-signal",
                    statement="The topic shows active enterprise experimentation, but implementation maturity varies significantly by workflow and governance model.",
                    status="mixed" if fallback_ids else "needs-review",
                    evidence_source_ids=fallback_ids,
                    rationale="The available source set indicates movement toward deployment, though evidence depth depends on the selected query.",
                )
            )

        return claims
