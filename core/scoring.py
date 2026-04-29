HIGH_RISK_KEYWORDS = [
    "Recently registered domain",
    "Invalid SSL certificate",
    "Too many redirects",
    "Uses IP address instead of domain",
    "Does not use HTTPS"
]

MEDIUM_RISK_KEYWORDS = [
    "Very long URL",
    "Suspicious keyword",
    "Suspicious TLD",
    "Too many subdomains"
]

def calculate_score(findings):
    score = 0

    for finding in findings:

        if any(keyword in finding for keyword in HIGH_RISK_KEYWORDS):
            score += 25

        elif any(keyword in finding for keyword in MEDIUM_RISK_KEYWORDS):
            score += 15

        else:
            score += 5

    score = min(score, 100)

    if score < 30:
        verdict = "SAFE"

    elif score < 60:
        verdict = "SUSPICIOUS"

    else:
        verdict = "HIGH RISK"

    return score, verdict