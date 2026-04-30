# 🔍 PhishGuard CLI

> A multi-layered phishing URL analyzer for SOC analysts and security researchers. Combines static analysis, DNS/WHOIS intelligence, SSL inspection, DOM behavior detection, and VirusTotal reputation into a single CLI workflow — with PDF report output.

---

## Features

| Module | What it checks |
|---|---|
| **URL Analysis** | Length, IP usage, suspicious keywords, TLD reputation, HTTPS enforcement |
| **Redirect Tracing** | Full redirect chain with hop-by-hop URLs, excessive redirect detection |
| **WHOIS Lookup** | Domain age, registrar, recently-registered domain flagging |
| **SSL Inspection** | Certificate issuer, expiry date, validity |
| **DOM Login Detection** | Headless browser scan for credential harvesting forms (password + email fields) |
| **Screenshot Capture** | Visual snapshot of the page for analyst review |
| **VirusTotal** | Submits URL and retrieves malicious/suspicious engine count |
| **Risk Scoring** | Weighted scoring engine → `SAFE` / `SUSPICIOUS` / `HIGH RISK` verdict |
| **PDF Report** | Auto-generated report with all findings |

---

## Requirements

- Python 3.9+
- Google Chrome (for Selenium-based checks)
- A [VirusTotal API key](https://www.virustotal.com/gui/my-apikey) (free tier works)

---

## Installation

```bash
# 1. Clone the repository
git clone https://github.com/wijdentl-tlili/Phishing-URL-Checker.git
cd Phishing-URL-Checker

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up your environment variables
cp .env.example .env
# Then edit .env and add your VirusTotal API key
```

### `.env` file

```env
VIRUSTOTAL_API_KEY=your_api_key_here
```

---

## Usage

```bash
python main.py <url>
```

### Sample Output

```
=== ANALYSIS RESULT ===
URL: https://bit.ly/3xxxxxx
Risk Score: 60
Verdict: HIGH RISK

Reasons:
- URL redirects 2 time(s)
- Redirect 1: https://bit.ly/3xxxxxx
- Redirect 2: https://docs.google.com/forms/d/1rzc-7-VyNN08ieY2MGWi7m-Nlz-0W38IS8xSWXp-kak/edit
- WHOIS lookup failed: can't subtract offset-naive and offset-aware datetimes
- Invalid SSL certificate
- Screenshot saved: outputs/screenshots/bit_ly_3xxxxxx.png
- VirusTotal: 1 malicious, 0 suspicious detections
- URL flagged as malicious by VirusTotal

[+] Check outputs/screenshots/ for visual preview

[+] PDF Report generated: outputs/reports/report_1777551549.pdf
```

---

## Risk Scoring

The scoring engine assigns weighted points to each finding:

| Severity | Keywords / Indicators | Points |
|---|---|---|
| **High** | Recently registered domain, Invalid SSL, IP-based URL, No HTTPS, Too many redirects | +25 |
| **Medium** | Very long URL, Suspicious keyword, Suspicious TLD, Too many subdomains | +15 |
| **Low** | Informational findings | +5 |

**Verdict thresholds:**

| Score | Verdict |
|---|---|
| 0 – 29 | ✅ SAFE |
| 30 – 59 | ⚠️ SUSPICIOUS |
| 60 – 100 | 🚨 HIGH RISK |

---

## Disclaimer

This tool is intended for **educational and authorized security research purposes only**. Do not use it to analyze URLs without proper authorization. The author is not responsible for any misuse.
