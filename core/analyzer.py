from checks.url_checks import run_url_checks
from core.scoring import calculate_score

def analyze_url(url):
    findings = []

    findings.extend(run_url_checks(url))

    risk_score, verdict = calculate_score(findings)

    return {
        "url": url,
        "risk_score": risk_score,
        "verdict": verdict,
        "reasons": findings
    }