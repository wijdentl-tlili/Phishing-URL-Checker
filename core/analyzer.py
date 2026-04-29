from checks.url_checks import run_url_checks
from checks.redirect_checker import check_redirects
from checks.whois_checker import check_whois
from checks.ssl_checker import check_ssl
from checks.screenshot_checker import capture_screenshot

from core.scoring import calculate_score

def analyze_url(url):
    findings = []

    # URL checks
    findings.extend(run_url_checks(url))

    # Redirect analysis
    findings.extend(check_redirects(url))

    # WHOIS analysis
    findings.extend(check_whois(url))

    # SSL analysis
    findings.extend(check_ssl(url))

    # Screenshot analysis
    findings.extend(capture_screenshot(url))

    risk_score, verdict = calculate_score(findings)

    return {
        "url": url,
        "risk_score": risk_score,
        "verdict": verdict,
        "reasons": findings
    }