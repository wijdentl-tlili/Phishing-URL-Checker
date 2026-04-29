import requests
from config import Config

def check_redirects(url):
    findings = []

    try:
        response = requests.get(
            url,
            timeout= Config.REQUEST_TIMEOUT,
            allow_redirects=True,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        redirects = response.history

        if redirects:
            findings.append(f"URL redirects {len(redirects)} time(s)")

            for i, redirect in enumerate(redirects, start=1):
                findings.append(
                    f"Redirect {i}: {redirect.url}"
                )

        # Excessive redirects
        if len(redirects) > 3:
            findings.append("Too many redirects")

    except requests.RequestException as e:
        findings.append(f"Redirect check failed: {str(e)}")

    return findings