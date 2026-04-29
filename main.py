import sys
from core.analyzer import analyze_url

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <url>")
        sys.exit(1)

    url = sys.argv[1]

    result = analyze_url(url)

    print("\n=== ANALYSIS RESULT ===")
    print(f"URL: {result['url']}")
    print(f"Risk Score: {result['risk_score']}")
    print(f"Verdict: {result['verdict']}")

    print("\nReasons:")
    for reason in result["reasons"]:
        print(f"- {reason}")
    print("\n[+] Check outputs/screenshots/ for visual preview")
if __name__ == "__main__":
    main()