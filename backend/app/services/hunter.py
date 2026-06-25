from app.models.schemas import HuntRequest, HuntResponse, BrandCandidate
from app.plugins.sources.seed_source import get_terms
from app.services.generator import generate_candidates
from app.plugins.checkers.domain_checker import check_domains
from app.plugins.jury.heuristic_jury import judge_name
from app.services.research_links import build_research_links

def run_hunt(request: HuntRequest) -> HuntResponse:
    terms = get_terms(request.concepts, request.languages)
    raw_candidates = generate_candidates(
        terms=terms,
        include_suffixes=request.include_suffixes,
        include_compounds=request.include_compounds,
        max_candidates=request.max_candidates,
    )

    results = []
    for candidate in raw_candidates:
        domains = check_domains(candidate["slug"], request.tlds)
        score, verdict, notes = judge_name(candidate["name"], [d.status for d in domains])
        results.append(
            BrandCandidate(
                name=candidate["name"],
                slug=candidate["slug"],
                origin=candidate["origin"],
                meanings=candidate["meanings"],
                categories=candidate["categories"],
                score=score,
                verdict=verdict,
                notes=notes,
                domains=domains,
                research_links=build_research_links(candidate["name"]),
            )
        )

    results.sort(key=lambda r: r.score, reverse=True)
    return HuntResponse(count=len(results), results=results)
