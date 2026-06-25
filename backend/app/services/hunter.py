from app.models.schemas import HuntRequest, HuntResponse, BrandCandidate
from app.services.word_repository import list_words
from app.services.generator import generate_candidates_from_words
from app.plugins.checkers.domain_checker import check_domains
from app.plugins.jury.heuristic_jury import judge_name
from app.services.research_links import build_research_links


def run_hunt(request: HuntRequest) -> HuntResponse:
    terms = []
    for concept in request.concepts:
        terms.extend(list_words(q=concept, limit=200))

    # remove duplicates
    seen = set()
    unique_terms = []
    for item in terms:
        if item.id not in seen and item.language in request.languages:
            seen.add(item.id)
            unique_terms.append(item)

    raw_candidates = generate_candidates_from_words(
        words=unique_terms,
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
