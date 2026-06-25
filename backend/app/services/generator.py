from app.models.db_schemas import WordOut
from app.services.text import title_word, slugify, is_clean

SUFFIXES = ["Labs", "Works", "Studio", "Automation", "Data", "Logic", "Code", "Base", "Ops"]


def generate_candidates_from_words(words: list[WordOut], include_suffixes: bool, include_compounds: bool, max_candidates: int) -> list[dict]:
    candidates = {}

    def add(name: str, word: WordOut):
        if not is_clean(name):
            return
        slug = slugify(name)
        if not (3 <= len(slug) <= 20):
            return
        if slug not in candidates:
            candidates[slug] = {
                "name": title_word(name),
                "slug": slug,
                "origin": word.origin,
                "meanings": list(word.meanings),
                "categories": list(word.categories),
            }

    for word in words:
        add(word.word, word)
        if include_suffixes:
            for suffix in SUFFIXES:
                add(f"{word.word}{suffix}", word)

    if include_compounds:
        for a in words:
            for b in words:
                if a.word == b.word:
                    continue
                combined = f"{a.word}{b.word}"
                slug = slugify(combined)
                if 6 <= len(slug) <= 18:
                    add(combined, a)

    return list(candidates.values())[:max_candidates]
