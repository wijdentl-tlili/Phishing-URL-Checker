import whois
from datetime import datetime

def check_whois(url):
    findings = []

    try:
        domain = url.split("//")[-1].split("/")[0]

        domain_info = whois.whois(domain)

        creation_date = domain_info.creation_date

        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        if creation_date:
            age_days = (datetime.now() - creation_date).days

            findings.append(f"Domain age: {age_days} days")

            if age_days < 30:
                findings.append("Recently registered domain")

        else:
            findings.append("Could not determine domain age")

        registrar = domain_info.registrar

        if registrar:
            findings.append(f"Registrar: {registrar}")

    except Exception as e:
        findings.append(f"WHOIS lookup failed: {str(e)}")

    return findings