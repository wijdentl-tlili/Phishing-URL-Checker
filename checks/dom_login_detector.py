from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def detect_login_form(url):
    findings = []

    try:
        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        driver.get(url)

        forms = driver.find_elements("tag name", "form")
        inputs = driver.find_elements("tag name", "input")

        has_password = any(i.get_attribute("type") == "password" for i in inputs)
        has_email = any(
            "email" in (i.get_attribute("type") or "").lower()
            or "user" in (i.get_attribute("name") or "").lower()
            for i in inputs
        )

        if forms and has_password:
            findings.append("Login form detected (potential credential harvesting page)")

        if has_password and has_email:
            findings.append("Credential input fields detected (email + password)")

        driver.quit()

    except Exception as e:
        findings.append(f"DOM analysis failed: {str(e)}")

    return findings