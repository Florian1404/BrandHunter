import urllib.parse


def build_research_links(name: str) -> dict[str, str]:
    q = urllib.parse.quote_plus(name)
    google_q = urllib.parse.quote_plus(f'"{name}"')
    return {
        "dpma": f"https://register.dpma.de/DPMAregister/marke/einsteiger?AKZ={q}",
        "euipo": f"https://euipo.europa.eu/eSearch/#basic/1+1+1+1/{q}",
        "handelsregister": "https://www.handelsregister.de/rp_web/mask.do?Typ=e",
        "google": f"https://www.google.com/search?q={google_q}",
        "github": f"https://github.com/search?q={q}&type=repositories",
        "linkedin": f"https://www.linkedin.com/search/results/companies/?keywords={q}",
    }
