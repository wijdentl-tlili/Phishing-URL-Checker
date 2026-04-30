from checks.url_checks import run_url_checks
from checks.redirect_checker import check_redirects
from checks.whois_checker import check_whois
from checks.ssl_checker import check_ssl
from checks.screenshot_checker import capture_screenshot
from checks.virustotal_checker import check_virustotal
from checks.dom_login_detector import detect_login_form
from core.dns_checker import is_domain_resolvable

from core.scoring import calculate_score

def analyze_url(url):
    findings = []
    if not is_domain_resolvable(url):
        return {
            "url": url,
            "risk_score": 100,
            "verdict": "INVALID DOMAIN / HIGHLY SUSPICIOUS",
            "reasons": [
                "Domain does not resolve (DNS failure)",
                "Possible fake or non-existent phishing infrastructure"
            ]
        }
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

    # Dom login analysis
    findings.extend(detect_login_form(url))

    # Virustotal analysis
    findings.extend(check_virustotal(url))

    risk_score, verdict = calculate_score(findings)

    return {
        "url": url,
        "risk_score": risk_score,
        "verdict": verdict,
        "reasons": findings
    }