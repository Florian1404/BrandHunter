from app.models.db_schemas import WordCreate
from app.services.word_repository import create_word, list_words

SEED = [
    WordCreate(
        word="Polaris",
        language="latin",
        origin="Astronomy",
        description="North Star. Symbol for orientation, reliability and guidance.",
        meanings=["north star", "orientation", "navigation", "constant point"],
        categories=["orientation", "navigation", "astronomy"],
        emotions={"trust": 0.95, "stability": 0.9, "safety": 0.85},
        sources=["seed"],
    ),
    WordCreate(
        word="Lotse",
        language="de",
        origin="Navigation",
        description="A pilot who guides ships safely through difficult waters.",
        meanings=["guide", "orientation", "safe passage"],
        categories=["orientation", "trust", "navigation"],
        emotions={"trust": 0.9, "safety": 0.8},
        sources=["seed"],
    ),
    WordCreate(
        word="Beacon",
        language="en",
        origin="Navigation",
        description="A light or signal that guides.",
        meanings=["signal", "guidance", "light"],
        categories=["orientation", "connection", "navigation"],
        emotions={"clarity": 0.8, "trust": 0.7},
        sources=["seed"],
    ),
    WordCreate(
        word="Faro",
        language="it",
        origin="Navigation",
        description="Italian and Spanish word for lighthouse.",
        meanings=["lighthouse", "signal", "guidance"],
        categories=["orientation", "navigation", "trust"],
        emotions={"clarity": 0.85, "trust": 0.75},
        sources=["seed"],
    ),
    WordCreate(
        word="Rumbo",
        language="es",
        origin="Navigation",
        description="Spanish word for course or direction.",
        meanings=["course", "direction", "orientation"],
        categories=["orientation", "navigation"],
        emotions={"clarity": 0.7, "energy": 0.65},
        sources=["seed"],
    ),
    WordCreate(
        word="Aegis",
        language="greek",
        origin="Greek Mythology",
        description="Protective shield associated with Zeus and Athena.",
        meanings=["shield", "protection", "trust"],
        categories=["mythology", "trust"],
        emotions={"safety": 0.95, "trust": 0.85},
        sources=["seed"],
    ),
    WordCreate(
        word="Bifrost",
        language="nordic",
        origin="Norse Mythology",
        description="Bridge between worlds.",
        meanings=["bridge", "connection", "transition"],
        categories=["mythology", "connection"],
        emotions={"clarity": 0.6, "innovation": 0.75},
        sources=["seed"],
    ),
    WordCreate(
        word="Awen",
        language="celtic",
        origin="Welsh / Celtic inspiration",
        description="Poetic inspiration or flowing spirit.",
        meanings=["inspiration", "flow", "creative spirit"],
        categories=["mythology", "craft", "clarity"],
        emotions={"warmth": 0.7, "innovation": 0.8},
        sources=["seed"],
    ),
]


def seed_words():
    existing = {w.word.lower() for w in list_words(limit=10000)}
    created = 0
    for item in SEED:
        if item.word.lower() not in existing:
            create_word(item)
            created += 1
    return {"created": created, "total_seed": len(SEED)}
