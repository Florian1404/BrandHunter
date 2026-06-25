import csv
import io
from app.models.schemas import BrandCandidate


def results_to_csv(results: list[BrandCandidate]) -> str:
    output = io.StringIO()
    fieldnames = ["name", "slug", "score", "verdict", "origin", "meanings", "categories", "notes", "domains", "dpma", "euipo", "google"]
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()

    for r in results:
        writer.writerow({
            "name": r.name,
            "slug": r.slug,
            "score": r.score,
            "verdict": r.verdict,
            "origin": r.origin,
            "meanings": "; ".join(r.meanings),
            "categories": "; ".join(r.categories),
            "notes": "; ".join(r.notes),
            "domains": "; ".join(f"{d.domain}: {d.status}" for d in r.domains),
            "dpma": r.research_links.get("dpma", ""),
            "euipo": r.research_links.get("euipo", ""),
            "google": r.research_links.get("google", ""),
        })
    return output.getvalue()
