import requests
import time
from config import Config

API_KEY = Config.VIRUSTOTAL_API_KEY
BASE_URL = "https://www.virustotal.com/api/v3/urls"

def check_virustotal(url):
    findings = []

    try:
        headers = {
            "x-apikey": API_KEY
        }

        # Step 1: submit URL
        response = requests.post(
            BASE_URL,
            headers=headers,
            data={"url": url},
            timeout=10
        )

        if response.status_code != 200:
            findings.append("VirusTotal submission failed")
            return findings

        analysis_id = response.json()["data"]["id"]

        # Step 2: wait for analysis
        time.sleep(10)

        report_url = f"https://www.virustotal.com/api/v3/analyses/{analysis_id}"

        report = requests.get(report_url, headers=headers).json()

        stats = report["data"]["attributes"]["stats"]

        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)

        findings.append(f"VirusTotal: {malicious} malicious, {suspicious} suspicious detections")

        if malicious > 0:
            findings.append("URL flagged as malicious by VirusTotal")

    except Exception as e:
        findings.append(f"VirusTotal error: {str(e)}")

    return findings