import socket
import ssl
from datetime import datetime

def check_ssl(url):
    findings = []

    try:
        hostname = url.split("//")[-1].split("/")[0]

        context = ssl.create_default_context()

        with socket.create_connection((hostname, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:

                cert = ssock.getpeercert()

                issuer = dict(
                    x[0] for x in cert['issuer']
                )

                findings.append(
                    f"SSL Issuer: {issuer.get('organizationName', 'Unknown')}"
                )

                expiry_date = datetime.strptime(
                    cert['notAfter'],
                    "%b %d %H:%M:%S %Y %Z"
                )

                days_left = (expiry_date - datetime.now()).days

                findings.append(
                    f"SSL expires in {days_left} days"
                )

                if days_left < 15:
                    findings.append("SSL certificate expires soon")

    except ssl.SSLError:
        findings.append("Invalid SSL certificate")

    except Exception as e:
        findings.append(f"SSL check failed: {str(e)}")

    return findings