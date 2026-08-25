import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def test_login_with_secret():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://ecommerce-playground.lambdatest.io/index.php?route=account/login")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Step 1: Read password from environment variable (secret)
    password = os.getenv("ECOMMERCE_PASSWORD")
    if not password:
        raise ValueError("❌ Secret not found. Please set ECOMMERCE_PASSWORD environment variable.")

    # Step 2: Enter credentials
    wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys("abdul.proffv@gmail.com")
    driver.find_element(By.ID, "input-password").send_keys(password)

    # Step 3: Click Login button
    driver.find_element(By.XPATH, "//input[@value='Login']").click()

    # Step 4: Assertion - verify My Account Dashboard
    dashboard_header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'My Account')]"))
    )

    assert dashboard_header.is_displayed(), "❌ Login failed using secret"
    print("✅ Test Passed: Login successful using secret.")

    driver.quit()

if __name__ == "__main__":
    test_login_with_secret()
