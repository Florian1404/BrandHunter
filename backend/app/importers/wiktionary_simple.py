"""
Simple Wiktionary style importer.

MVP bewusst simpel:
  • erwartet Text/TSV/CSV mit einem Eintrag pro Zeile
  • Formate:
      word
      word<TAB>meaning
      word;meaning
      word,meaning
  • kann lokale Datei oder URL lesen
  • erzeugt WordCreate Objekte für SQLite

Später ersetzen wir das durch echte Dumps und Parser.
"""

from __future__ import annotations

import csv
import urllib.request
from pathlib import Path

from app.models.db_schemas import WordCreate
from app.models.import_schemas import ImportRequest, ImportResult
from app.services.import_tools import existing_slugs, safe_create_word, guess_categories_from_text, guess_emotions_from_text
from app.services.text import slugify, is_clean

DEFAULT_WORDS = [
    ("Atlas", "a collection of maps; a figure associated with carrying and orientation"),
    ("Beacon", "a signal fire or light used as guidance"),
    ("Vector", "a quantity with direction and magnitude"),
    ("Anchor", "a device providing stability and safety"),
    ("Bridge", "a structure connecting two sides"),
    ("Compass", "an instrument for orientation and direction"),
    ("Signal", "a message or indication used for communication"),
    ("Forge", "a place where things are shaped and built"),
    ("Orbit", "a path around a body in space"),
    ("Nexus", "a connection or link"),
    ("Aegis", "protection or sponsorship"),
    ("Argo", "a mythological ship associated with expedition"),
    ("Iris", "a messenger figure in Greek mythology"),
    ("Logos", "reason, word, order"),
    ("Awen", "poetic inspiration in Welsh tradition"),
    ("Lugh", "Celtic figure associated with light and skill"),
    ("Brigid", "Celtic figure associated with fire, craft and inspiration"),
    ("Bifrost", "mythological bridge between worlds"),
    ("Huginn", "thought, one of Odin's ravens"),
    ("Muninn", "memory, one of Odin's ravens"),
]

def read_text_from_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "BrandHunterAI/0.3"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="ignore")

def parse_lines(text: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue

        if "\t" in line:
            parts = line.split("\t", 1)
        elif ";" in line:
            parts = line.split(";", 1)
        elif "," in line:
            parts = line.split(",", 1)
        else:
            parts = [line, ""]

        word = parts[0].strip()
        meaning = parts[1].strip() if len(parts) > 1 else ""

        if word:
            rows.append((word, meaning))
    return rows

def import_simple_words(request: ImportRequest) -> ImportResult:
    source_name = request.source_url or "built-in semantic seed"
    errors: list[str] = []

    if request.source_url:
        try:
            if request.source_url.startswith("http://") or request.source_url.startswith("https://"):
                text = read_text_from_url(request.source_url)
            else:
                text = Path(request.source_url).read_text(encoding="utf-8", errors="ignore")
            rows = parse_lines(text)
        except Exception as exc:
            return ImportResult(
                source=source_name,
                language=request.language,
                scanned=0,
                imported=0,
                skipped=0,
                errors=[str(exc)],
            )
    else:
        rows = DEFAULT_WORDS

    rows = rows[: request.limit]
    known = existing_slugs()
    imported = 0
    skipped = 0
    scanned = 0

    for word, meaning in rows:
        scanned += 1
        slug = slugify(word)

        if not word or len(slug) < 3 or len(slug) > 24 or not is_clean(word):
            skipped += 1
            continue

        text = f"{word} {meaning}"
        payload = WordCreate(
            word=word,
            language=request.language,
            origin="Wiktionary/simple",
            description=meaning or None,
            meanings=[meaning] if meaning else [],
            categories=guess_categories_from_text(text),
            emotions=guess_emotions_from_text(text),
            sources=["wiktionary-simple"],
        )

        if request.dry_run:
            imported += 1
            continue

        ok, error = safe_create_word(payload, known)
        if ok:
            imported += 1
        else:
            skipped += 1
            if error and error != "duplicate":
                errors.append(f"{word}: {error}")

    return ImportResult(
        source=source_name,
        language=request.language,
        scanned=scanned,
        imported=imported,
        skipped=skipped,
        errors=errors[:25],
    )
