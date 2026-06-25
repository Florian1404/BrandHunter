import socket
import time
import urllib.error
import urllib.request
from app.models.schemas import DomainResult

RDAP_ENDPOINTS = {
    "de": "https://rdap.denic.de/domain/{domain}",
    "com": "https://rdap.verisign.com/com/v1/domain/{domain}",
    "eu": "https://rdap.europa.eu/domain/{domain}",
    "io": "https://rdap.nic.io/domain/{domain}",
    "tech": "https://rdap.nic.tech/domain/{domain}",
}


def rdap_status(domain: str, timeout: float = 8.0) -> str:
    tld = domain.rsplit(".", 1)[-1].lower()
    endpoint = RDAP_ENDPOINTS.get(tld)
    if not endpoint:
        return "unknown"
    req = urllib.request.Request(endpoint.format(domain=domain), headers={"User-Agent": "BrandHunterAI/0.2"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if 200 <= resp.status < 300:
                return "taken"
            if resp.status == 404:
                return "free"
            return "unknown"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "free"
        return "unknown"
    except Exception:
        return "unknown"


def dns_has_record(domain: str) -> bool:
    try:
        socket.gethostbyname(domain)
        return True
    except socket.gaierror:
        return False


def check_one(domain: str) -> str:
    status = rdap_status(domain)
    if status == "taken":
        return "belegt"
    if status == "free":
        return "wahrscheinlich frei"
    if dns_has_record(domain):
        return "belegt"
    return "unbekannt/moeglich frei"


def check_domains(slug: str, tlds: list[str], delay: float = 0.15) -> list[DomainResult]:
    results = []
    for tld in tlds:
        domain = f"{slug}.{tld.lstrip('.')}"
        results.append(DomainResult(domain=domain, status=check_one(domain)))
        time.sleep(delay)
    return results
