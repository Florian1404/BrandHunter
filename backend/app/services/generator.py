from app.plugins.sources.seed_source import SemanticTerm
from app.services.text import title_word, slugify, is_clean

SUFFIXES = ["Labs", "Works", "Studio", "Automation", "Data", "Logic", "Code", "Base", "Ops"]

def generate_candidates(terms: list[SemanticTerm], include_suffixes: bool, include_compounds: bool, max_candidates: int) -> list[dict]:
    candidates = {}

    def add(name: str, term: SemanticTerm):
        if not is_clean(name):
            return
        slug = slugify(name)
        if not (3 <= len(slug) <= 20):
            return
        if slug not in candidates:
            candidates[slug] = {
                "name": title_word(name),
                "slug": slug,
                "origin": term.origin,
                "meanings": list(term.meanings),
                "categories": list(term.categories),
            }

    for term in terms:
        add(term.word, term)
        if include_suffixes:
            for suffix in SUFFIXES:
                add(f"{term.word}{suffix}", term)

    if include_compounds:
        for a in terms:
            for b in terms:
                if a.word == b.word:
                    continue
                combined = f"{a.word}{b.word}"
                slug = slugify(combined)
                if 6 <= len(slug) <= 18:
                    add(combined, a)

    return list(candidates.values())[:max_candidates]
