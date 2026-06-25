import sqlite3
from app.models.db_schemas import WordCreate, WordUpdate, WordOut
from app.services.database import connect, get_or_create
from app.services.slug import slugify

def row_to_word(con: sqlite3.Connection, row) -> WordOut:
    word_id = row["id"]

    meanings = [
        r["meaning"] for r in con.execute(
            "SELECT meaning FROM meanings WHERE word_id = ? ORDER BY id",
            (word_id,),
        ).fetchall()
    ]

    categories = [
        r["name"] for r in con.execute(
            """
            SELECT c.name FROM categories c
            JOIN word_categories wc ON wc.category_id = c.id
            WHERE wc.word_id = ?
            ORDER BY c.name
            """,
            (word_id,),
        ).fetchall()
    ]

    emotions = {
        r["name"]: r["weight"] for r in con.execute(
            """
            SELECT e.name, we.weight FROM emotions e
            JOIN word_emotions we ON we.emotion_id = e.id
            WHERE we.word_id = ?
            ORDER BY e.name
            """,
            (word_id,),
        ).fetchall()
    }

    sources = [
        r["name"] for r in con.execute(
            """
            SELECT s.name FROM sources s
            JOIN word_sources ws ON ws.source_id = s.id
            WHERE ws.word_id = ?
            ORDER BY s.name
            """,
            (word_id,),
        ).fetchall()
    ]

    return WordOut(
        id=row["id"],
        word=row["word"],
        slug=row["slug"],
        language=row["language"],
        origin=row["origin"],
        pronunciation=row["pronunciation"],
        description=row["description"],
        meanings=meanings,
        categories=categories,
        emotions=emotions,
        sources=sources,
    )

def create_word(payload: WordCreate) -> WordOut:
    slug = slugify(payload.word)

    with connect() as con:
        cur = con.execute(
            """
            INSERT INTO words (word, slug, language, origin, pronunciation, description)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (payload.word.strip(), slug, payload.language.strip(), payload.origin, payload.pronunciation, payload.description),
        )
        word_id = int(cur.lastrowid)
        replace_details(con, word_id, payload)
        row = con.execute("SELECT * FROM words WHERE id = ?", (word_id,)).fetchone()
        return row_to_word(con, row)

def replace_details(con: sqlite3.Connection, word_id: int, payload: WordCreate | WordUpdate) -> None:
    con.execute("DELETE FROM meanings WHERE word_id = ?", (word_id,))
    con.execute("DELETE FROM word_categories WHERE word_id = ?", (word_id,))
    con.execute("DELETE FROM word_emotions WHERE word_id = ?", (word_id,))
    con.execute("DELETE FROM word_sources WHERE word_id = ?", (word_id,))

    for meaning in payload.meanings:
        meaning = meaning.strip()
        if meaning:
            con.execute("INSERT INTO meanings (word_id, meaning) VALUES (?, ?)", (word_id, meaning))

    for category in payload.categories:
        category = category.strip().lower()
        if category:
            category_id = get_or_create(con, "categories", category)
            con.execute(
                "INSERT OR IGNORE INTO word_categories (word_id, category_id) VALUES (?, ?)",
                (word_id, category_id),
            )

    for emotion, weight in payload.emotions.items():
        emotion = emotion.strip().lower()
        if emotion:
            emotion_id = get_or_create(con, "emotions", emotion)
            con.execute(
                "INSERT OR REPLACE INTO word_emotions (word_id, emotion_id, weight) VALUES (?, ?, ?)",
                (word_id, emotion_id, float(weight)),
            )

    for source in payload.sources:
        source = source.strip()
        if source:
            row = con.execute("SELECT id FROM sources WHERE name = ?", (source,)).fetchone()
            if row:
                source_id = int(row["id"])
            else:
                cur = con.execute("INSERT INTO sources (name) VALUES (?)", (source,))
                source_id = int(cur.lastrowid)
            con.execute(
                "INSERT OR IGNORE INTO word_sources (word_id, source_id) VALUES (?, ?)",
                (word_id, source_id),
            )

def update_word(word_id: int, payload: WordUpdate) -> WordOut:
    with connect() as con:
        con.execute(
            """
            UPDATE words
            SET word = ?, slug = ?, language = ?, origin = ?, pronunciation = ?, description = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (payload.word.strip(), slugify(payload.word), payload.language.strip(), payload.origin, payload.pronunciation, payload.description, word_id),
        )
        replace_details(con, word_id, payload)
        row = con.execute("SELECT * FROM words WHERE id = ?", (word_id,)).fetchone()
        if not row:
            raise KeyError("word not found")
        return row_to_word(con, row)

def get_word(word_id: int) -> WordOut | None:
    with connect() as con:
        row = con.execute("SELECT * FROM words WHERE id = ?", (word_id,)).fetchone()
        if not row:
            return None
        return row_to_word(con, row)

def list_words(q: str | None = None, limit: int = 100) -> list[WordOut]:
    with connect() as con:
        if q:
            like = f"%{q.lower()}%"
            rows = con.execute(
                """
                SELECT DISTINCT w.* FROM words w
                LEFT JOIN meanings m ON m.word_id = w.id
                WHERE lower(w.word) LIKE ? OR lower(w.origin) LIKE ? OR lower(m.meaning) LIKE ?
                ORDER BY w.word
                LIMIT ?
                """,
                (like, like, like, limit),
            ).fetchall()
        else:
            rows = con.execute("SELECT * FROM words ORDER BY word LIMIT ?", (limit,)).fetchall()
        return [row_to_word(con, row) for row in rows]

def delete_word(word_id: int) -> None:
    with connect() as con:
        con.execute("DELETE FROM words WHERE id = ?", (word_id,))
