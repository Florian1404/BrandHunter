from app.models.schemas import ExploreRequest, ExploreResponse, SemanticNode
from app.plugins.sources.seed_source import all_terms

def explore(request: ExploreRequest) -> ExploreResponse:
    concept = request.concept.lower()
    nodes = []
    for term in all_terms(request.languages):
        haystack = " ".join(term.categories + term.meanings + [term.word, term.origin]).lower()
        if concept in haystack:
            nodes.append(SemanticNode(
                word=term.word,
                language=term.language,
                origin=term.origin,
                meanings=term.meanings,
                categories=term.categories,
            ))
    return ExploreResponse(count=len(nodes), nodes=nodes)
