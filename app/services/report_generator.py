from __future__ import annotations

from datetime import date
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from app.models.research import Claim, ResearchReport, ResearchSource


class ReportGenerator:
    def __init__(self, template_dir: Path | None = None) -> None:
        base_dir = Path(__file__).resolve().parents[2]
        self.template_dir = template_dir or base_dir / "app" / "templates"
        self.environment = Environment(
            loader=FileSystemLoader(self.template_dir),
            autoescape=select_autoescape(disabled_extensions=("md",)),
            trim_blocks=True,
            lstrip_blocks=True,
        )

    def build_report(self, query: str, claims: list[Claim], sources: list[ResearchSource]) -> ResearchReport:
        title = f"Research Brief: {query}"
        executive_summary = (
            "This brief synthesizes the strongest source-backed signals for the requested topic, "
            "highlights implementation constraints, and maps each core claim to its evidence base."
        )
        key_findings = [claim.statement for claim in claims]
        risks = [
            "Evidence can skew toward vendor narratives if collection filters are too narrow.",
            "Without explicit freshness thresholds, stale material may overstate current capabilities.",
        ]
        opportunities = [
            "Standardized claim-to-source mapping improves analyst review and stakeholder trust.",
            "Reusable collection and dedupe layers reduce turnaround time for recurring briefs.",
        ]
        return ResearchReport(
            report_id="report-market-brief",
            title=title,
            query=query,
            created_on=date.today(),
            executive_summary=executive_summary,
            key_findings=key_findings,
            risks=risks,
            opportunities=opportunities,
            claims=claims,
            sources=sources,
        )

    def render_markdown(self, report: ResearchReport, output_path: Path) -> Path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        template = self.environment.get_template("report.md.j2")
        rendered = template.render(report=report)
        output_path.write_text(rendered, encoding="utf-8")
        return output_path
