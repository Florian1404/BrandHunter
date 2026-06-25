BAD_SUBSTRINGS = [
    "pimmel", "zipfel", "arsch", "anus", "sex", "porno", "nazi", "hitler",
    "isis", "kkk", "fuck", "shit", "dick", "cum", "hure", "nutte", "kokain",
    "meth", "heroin", "syph", "herpes", "pilz", "warze", "furz", "kack",
]

GENERIC_WORDS = [
    "tech", "digital", "smart", "cloud", "solution", "solutions", "consulting",
    "systems", "system", "it", "group", "service", "services", "expert",
    "experts", "pro", "plus", "24", "360", "center", "global",
]


def title_word(word: str) -> str:
    return "".join(part[:1].upper() + part[1:].lower() for part in word.split())


def slugify(name: str) -> str:
    label = name.lower()
    replacements = {
        "ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss",
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
        "à": "a", "è": "e", "ì": "i", "ò": "o", "ù": "u",
        "ñ": "n", "ç": "c", "ø": "o", "å": "a", "æ": "ae",
        "þ": "th", "ð": "d", " ": "", "_": "", ".": ""
    }
    for src, dst in replacements.items():
        label = label.replace(src, dst)
    return "".join(ch for ch in label if ch.isalnum() or ch == "-").strip("-")


def is_clean(name: str) -> bool:
    slug = slugify(name)
    return not any(bad in slug for bad in BAD_SUBSTRINGS)
