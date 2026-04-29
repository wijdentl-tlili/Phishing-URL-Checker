import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SUSPICIOUS_KEYWORDS = [
        "login",
        "verify",
        "secure",
        "update",
        "bank",
        "confirm",
        "account",
        "paypal"
    ]

    SUSPICIOUS_TLDS = [
        "xyz",
        "top",
        "click",
        "gq",
        "tk"
    ]
    # APIs
    VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY")

    # App settings
    REQUEST_TIMEOUT = 10
    REDIRECT_LIMIT = 5

    # Output paths
    SCREENSHOT_DIR = "outputs/screenshots"
    REPORT_DIR = "outputs/reports"