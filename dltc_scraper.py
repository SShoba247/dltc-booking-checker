"""
DLTC Scraper (internal use)
- This is a template using selenium. Update selectors and logic after inspecting the live NaTIS pages.
- It fetches booking results and POSTs them to the backend /api/update with X-API-KEY header.
"""

import os, time, json, requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

BACKEND_API = os.environ.get("DLTC_BACKEND_API", "http://localhost:5000")
API_KEY = os.environ.get("DLTC_API_KEY", "zX8qj5UeV2mL9bYw7HrN3tP0KaJ6cF1o")

def scrape_and_push():
    options = Options()
    # Use new headless flag for recent chrome drivers
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    results = []
    try:
        driver.get("https://online.natis.gov.za/#/")
        time.sleep(5)
        # TODO: update the DOM interactions below with real selectors
        results = [
            {"dltc":"Sandton DLTC","date":"2025-08-15","distance":"5 km"},
            {"dltc":"Midrand DLTC","date":"2025-08-17","distance":"18 km"},
            {"dltc":"Randburg DLTC","date":"2025-08-20","distance":"10 km"}
        ]
    except Exception as e:
        print("Scrape error:", e)
    finally:
        try:
            driver.quit()
        except:
            pass
    # push to backend
    url = BACKEND_API.rstrip("/") + "/api/update"
    headers = {"Content-Type":"application/json", "X-API-KEY": API_KEY}
    try:
        resp = requests.post(url, headers=headers, json=results, timeout=20)
        print("Push status:", resp.status_code, resp.text)
    except Exception as e:
        print("Push error:", e)

if __name__ == "__main__":
    scrape_and_push()
