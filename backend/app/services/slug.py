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
