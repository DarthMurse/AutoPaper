from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import requests

def ieee_init_driver():
    options = webdriver.ChromeOptions()

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 30)

    driver.get("https://ieeexplore.ieee.org/document/10254579")

    # Login
    inst_login = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Institutional Sign In")))
    inst_login.click()

    # Click your university
    university = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "stats-Global_Inst_sign_in_seamlessaccess_access_through_your_institution_btn")))
    university.click()

    textbox = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "stats-Global_Inst_Inst_signin_typeahead_")))
    textbox.send_keys("Zhejiang University")

    school_link = wait.until(EC.element_to_be_clickable((By.ID, "Zhejiang University")))
    school_link.click()

    school_username = wait.until(EC.presence_of_element_located((By.ID, "username")))
    school_username.send_keys("12421105")
    school_password = wait.until(EC.presence_of_element_located((By.ID, "password")))
    school_password.send_keys("sb20011017")
    school_sign_in = wait.until(EC.element_to_be_clickable((By.ID, "dl")))
    school_sign_in.click()
    return driver

def ieee_download(driver, name):
    wait = WebDriverWait(driver, 30)
    driver.get("https://ieeexplore.ieee.org/document/" + name)
    pdf_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[class='xpl-btn-pdf stats-document-lh-action-downloadPdf_2 pdf']")))
    pdf_button.click()
    iframes = wait.until(EC.presence_of_all_elements_located((By.TAG_NAME, "iframe")))
    actual_url = ""
    for item in iframes:
        if len(item.get_attribute("src")) > 10:
            actual_url = item.get_attribute("src")
            break

    # Create a requests session
    session = requests.Session()

    # Copy all cookies from Selenium to requests
    for cookie in driver.get_cookies():
        session.cookies.set(cookie['name'], cookie['value'])

    # Set headers to mimic a real browser
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
        "Referer": driver.current_url,
    })

    response = session.get(actual_url, timeout=30)

    # Check if download succeeded
    if response.status_code == 200:
        print("✅ PDF downloaded successfully.")
    else:
        print(f"❌ Failed to download PDF. Status code: {response.status_code}")
        print(response.text[:500])  # Print first 500 chars for debugging

    download_dir = "downloads/"
    os.makedirs(download_dir, exist_ok=True)

    # Full file path
    filename = name + ".pdf"
    filepath = os.path.join(download_dir, filename)

    # Write PDF to file
    with open(filepath, "wb") as f:
        f.write(response.content)

    print(f"💾 Saved to: {filepath}")

def main():
    names = ["10254579", "11043249"]
    driver = ieee_init_driver()
    for name in names:
        ieee_download(driver, name)

if __name__ == "__main__":
    main()
