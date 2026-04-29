def calculate_score(findings):
    score = len(findings) * 15

    if score > 100:
        score = 100

    if score < 30:
        verdict = "SAFE"
    elif score < 60:
        verdict = "SUSPICIOUS"
    else:
        verdict = "HIGH RISK"

    return score, verdict