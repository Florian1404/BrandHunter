from app.services.text import slugify, BAD_SUBSTRINGS, GENERIC_WORDS


def judge_name(name: str, domain_statuses: list[str]) -> tuple[int, str, list[str]]:
    slug = slugify(name)
    lower = name.lower()
    notes = []
    score = 0

    if 4 <= len(slug) <= 12:
        score += 18
    elif len(slug) <= 16:
        score += 10
    else:
        score -= 15
        notes.append("too long")

    if " " not in name and "-" not in name:
        score += 8
    else:
        notes.append("contains separator")

    vowels = sum(1 for c in slug if c in "aeiou")
    if vowels >= 2:
        score += 8
    else:
        score -= 10
        notes.append("hard to pronounce")

    if any(bad in slug for bad in BAD_SUBSTRINGS):
        score -= 100
        notes.append("troll word")

    if any(g in lower for g in GENERIC_WORDS):
        score -= 8
        notes.append("generic")

    if any(slug.endswith(e) for e in ["vax", "vir", "xan", "zol", "pril", "mab", "nix", "rix", "vix"]):
        score -= 20
        notes.append("pharma sound")

    for status in domain_statuses:
        if status == "wahrscheinlich frei":
            score += 12
        elif status == "belegt":
            score -= 10

    if score >= 70:
        verdict = "strong candidate"
    elif score >= 50:
        verdict = "interesting"
    elif score >= 30:
        verdict = "medium"
    else:
        verdict = "discard"

    return max(score, 0), verdict, notes
