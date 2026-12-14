"""Generate and save readable Markdown and structured JSON reports."""
from datetime import datetime
from pathlib import Path
import json
import re


def create_markdown_report(result: dict) -> str:
    sections = [
        f"# Travel Plan: {result['destination']}",
        f"**Budget:** {result['budget']}  \n**Days:** {result['days']}  \n**Interests:** {result['interests']}",
        "## Budget Analysis\n```json\n" + json.dumps(result["budget_analysis"], ensure_ascii=False, indent=2) + "\n```",
        "## Itinerary\n```json\n" + json.dumps(result["itinerary"], ensure_ascii=False, indent=2) + "\n```",
        "## Recommendations\n```json\n" + json.dumps(result["recommendations"], ensure_ascii=False, indent=2) + "\n```",
        "## Evaluation\n```json\n" + json.dumps(result["evaluation"], ensure_ascii=False, indent=2) + "\n```",
        "## Data notes\nPlace costs are sample estimates, not live prices. Guide retrieval uses Sentence Transformers embeddings with FAISS semantic search; verify travel details before making bookings.",
    ]
    return "\n\n".join(sections)


def save_reports(result: dict, output_dir: str | Path = "outputs") -> tuple[Path, Path]:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_city = re.sub(r"[^a-zA-Z0-9_-]", "_", result["destination"])
    markdown_path = output_path / f"travel_report_{safe_city}_{stamp}.md"
    json_path = output_path / f"travel_result_{safe_city}_{stamp}.json"
    markdown_path.write_text(create_markdown_report(result), encoding="utf-8")
    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return markdown_path, json_path
