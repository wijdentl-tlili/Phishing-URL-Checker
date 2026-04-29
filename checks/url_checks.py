import re
import validators
import tldextract
from urllib.parse import urlparse

SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "secure",
    "update",
    "bank",
    "confirm",
    "account",
    "paypal"
]

SUSPICIOUS_TLDS = [
    "xyz",
    "top",
    "click",
    "gq",
    "tk"
]

def run_url_checks(url):
    findings = []

    # URL validation
    if not validators.url(url):
        findings.append("Invalid URL format")
        return findings

    parsed = urlparse(url)

    # URL length
    if len(url) > 75:
        findings.append("Very long URL")

    # IP address detection
    ip_pattern = r"(?:\d{1,3}\.){3}\d{1,3}"
    if re.search(ip_pattern, parsed.netloc):
        findings.append("Uses IP address instead of domain")

    # Suspicious keywords
    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in url.lower():
            findings.append(f"Suspicious keyword detected: {keyword}")

    # Too many subdomains
    extracted = tldextract.extract(url)
    subdomains = extracted.subdomain.split(".")

    if len(subdomains) > 2:
        findings.append("Too many subdomains")

    # Suspicious TLD
    if extracted.suffix in SUSPICIOUS_TLDS:
        findings.append(f"Suspicious TLD detected: .{extracted.suffix}")

    # HTTP instead of HTTPS
    if parsed.scheme != "https":
        findings.append("Does not use HTTPS")

    return findings