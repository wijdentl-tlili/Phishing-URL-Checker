from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from config import Config
import os
from datetime import datetime

OUTPUT_DIR = Config.REPORT_DIR

def generate_pdf_report(result):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    filename = f"{OUTPUT_DIR}/report_{int(datetime.now().timestamp())}.pdf"

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("SOC PHISHING ANALYSIS REPORT", styles["Title"]))
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"URL: {result['url']}", styles["Normal"]))
    content.append(Paragraph(f"Risk Score: {result['risk_score']}", styles["Normal"]))
    content.append(Paragraph(f"Verdict: {result['verdict']}", styles["Normal"]))
    content.append(Spacer(1, 12))

    content.append(Paragraph("Findings:", styles["Heading2"]))

    for reason in result["reasons"]:
        content.append(Paragraph(f"- {reason}", styles["Normal"]))

    doc.build(content)

    return filename