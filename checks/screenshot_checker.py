import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from config import Config



def capture_screenshot(url):
    findings = []

    try:
        os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)

        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        driver.set_page_load_timeout(15)

        driver.get(url)

        time.sleep(3)

        filename = url.replace("http://", "").replace("https://", "")
        filename = filename.replace("/", "_").replace(".", "_")

        file_path = f"{Config.SCREENSHOT_DIR}/{filename}.png"
        
        driver.save_screenshot(file_path)

        driver.quit()

        findings.append(f"Screenshot saved: {file_path}")

    except Exception as e:
        findings.append(f"Screenshot failed: {str(e)}")

    return findings