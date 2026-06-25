from app.models.db_schemas import WordCreate
from app.services.word_repository import create_word, list_words
from app.services.text import slugify

def existing_slugs() -> set[str]:
    return {w.slug for w in list_words(limit=100000)}

def safe_create_word(payload: WordCreate, known_slugs: set[str]) -> tuple[bool, str | None]:
    slug = slugify(payload.word)
    if slug in known_slugs:
        return False, "duplicate"

    try:
        create_word(payload)
        known_slugs.add(slug)
        return True, None
    except Exception as exc:
        return False, str(exc)

def guess_categories_from_text(text: str) -> list[str]:
    lower = text.lower()
    categories = set()

    hints = {
        "orientation": ["guide", "direction", "navigation", "path", "way", "course", "star", "compass"],
        "trust": ["safe", "secure", "shield", "protect", "reliable", "stable", "anchor"],
        "connection": ["bridge", "link", "connect", "join", "network"],
        "clarity": ["clear", "light", "signal", "beacon", "visible"],
        "craft": ["craft", "make", "build", "forge", "skill"],
        "technology": ["code", "data", "system", "logic", "network", "machine"],
        "mythology": ["god", "goddess", "myth", "legend", "saga"],
        "astronomy": ["star", "sun", "moon", "planet", "constellation"],
    }

    for category, words in hints.items():
        if any(w in lower for w in words):
            categories.add(category)

    return sorted(categories) or ["general"]

def guess_emotions_from_text(text: str) -> dict[str, float]:
    lower = text.lower()
    emotions = {}

    hints = {
        "trust": ["safe", "secure", "reliable", "stable", "protect"],
        "clarity": ["clear", "light", "visible", "signal"],
        "stability": ["stable", "fixed", "anchor", "constant"],
        "energy": ["force", "drive", "motion", "power"],
        "innovation": ["new", "create", "invent", "future"],
    }

    for emotion, words in hints.items():
        if any(w in lower for w in words):
            emotions[emotion] = 0.7

    return emotions
