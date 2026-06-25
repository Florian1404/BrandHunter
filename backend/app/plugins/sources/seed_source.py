from dataclasses import dataclass
from typing import List

@dataclass(frozen=True)
class SemanticTerm:
    word: str
    language: str
    origin: str
    meanings: List[str]
    categories: List[str]

TERMS = [
    SemanticTerm("Lotse", "de", "Navigation", ["guidance", "orientation", "escort"], ["orientation", "trust"]),
    SemanticTerm("Kompass", "de", "Navigation", ["orientation", "direction"], ["orientation"]),
    SemanticTerm("Anker", "de", "Nautic", ["stability", "trust", "safety"], ["trust"]),
    SemanticTerm("Leitstern", "de", "Astronomy", ["guiding star", "orientation"], ["orientation"]),
    SemanticTerm("Klarheit", "de", "Abstract", ["clarity", "order"], ["clarity", "order"]),
    SemanticTerm("Fokus", "de", "Optics", ["focus", "precision"], ["precision", "clarity"]),
    SemanticTerm("Bruecke", "de", "Architecture", ["bridge", "connection", "integration"], ["connection"]),
    SemanticTerm("Kern", "de", "Technology", ["core", "essence", "stability"], ["trust", "technology"]),
    SemanticTerm("Impuls", "de", "Physics", ["momentum", "drive", "energy"], ["physics", "energy"]),
    SemanticTerm("Anchor", "en", "Nautic", ["trust", "stability"], ["trust"]),
    SemanticTerm("Beacon", "en", "Navigation", ["signal", "guidance"], ["orientation"]),
    SemanticTerm("Vector", "en", "Math", ["direction", "magnitude"], ["precision", "physics"]),
    SemanticTerm("Signal", "en", "Technology", ["message", "connection"], ["connection", "technology"]),
    SemanticTerm("Bussola", "it", "Navigation", ["compass", "orientation"], ["orientation"]),
    SemanticTerm("Faro", "it", "Navigation", ["lighthouse", "signal"], ["orientation", "trust"]),
    SemanticTerm("Ponte", "it", "Architecture", ["bridge", "connection"], ["connection"]),
    SemanticTerm("Rumbo", "es", "Navigation", ["course", "direction"], ["orientation"]),
    SemanticTerm("Puente", "es", "Architecture", ["bridge", "connection"], ["connection"]),
    SemanticTerm("Nexo", "es", "Abstract", ["link", "connection"], ["connection"]),
    SemanticTerm("Nordlys", "nordic", "Norwegian", ["northern lights", "light"], ["orientation"]),
    SemanticTerm("Vegvisir", "nordic", "Icelandic", ["wayfinder", "orientation"], ["orientation"]),
    SemanticTerm("Stjarna", "nordic", "Icelandic", ["star"], ["orientation"]),
    SemanticTerm("Bifrost", "nordic", "Mythology", ["bridge between worlds"], ["connection", "mythology"]),
    SemanticTerm("Muninn", "nordic", "Mythology", ["memory", "knowledge"], ["knowledge", "mythology"]),
    SemanticTerm("Huginn", "nordic", "Mythology", ["thought", "knowledge"], ["knowledge", "mythology"]),
    SemanticTerm("Aegis", "greek", "Mythology", ["shield", "protection"], ["trust", "mythology"]),
    SemanticTerm("Argo", "greek", "Mythology", ["ship", "expedition"], ["orientation", "mythology"]),
    SemanticTerm("Iris", "greek", "Mythology", ["messenger", "signal"], ["connection", "mythology"]),
    SemanticTerm("Atlas", "greek", "Mythology", ["carrier", "map", "orientation"], ["orientation", "mythology"]),
    SemanticTerm("Logos", "greek", "Philosophy", ["reason", "word", "order"], ["clarity", "knowledge"]),
    SemanticTerm("Awen", "celtic", "Welsh", ["inspiration", "spirit"], ["knowledge", "mythology"]),
    SemanticTerm("Lugh", "celtic", "Mythology", ["light", "craft", "skill"], ["craft", "mythology"]),
    SemanticTerm("Brigid", "celtic", "Mythology", ["fire", "craft", "inspiration"], ["craft", "mythology"]),
    SemanticTerm("Nemeton", "celtic", "Sacred place", ["sacred place", "center"], ["trust", "mythology"]),
]

def get_terms(concepts: list[str], languages: list[str]) -> list[SemanticTerm]:
    concepts_l = {c.lower() for c in concepts}
    languages_l = {l.lower() for l in languages}
    out = []
    for term in TERMS:
        if languages_l and term.language.lower() not in languages_l:
            continue
        if concepts_l and not concepts_l.intersection({c.lower() for c in term.categories}):
            continue
        out.append(term)
    return out

def all_terms(languages: list[str]) -> list[SemanticTerm]:
    languages_l = {l.lower() for l in languages}
    return [t for t in TERMS if not languages_l or t.language.lower() in languages_l]
