import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Dataset: 3 rows of credentials
credentials = [
    {"email": "abdul.proffv@gmail.com", "password": os.getenv("ECOMMERCE_PASSWORD", "Abdul@2016")},  # valid
    {"email": "invalid_user@gmail.com", "password": "WrongPass"},  # invalid
    {"email": "abdul.test@gmail.com", "password": "Test1234"}      # another invalid
]

def login_test(email, password):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://ecommerce-playground.lambdatest.io/index.php?route=account/login")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Enter credentials
    wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys(email)
    driver.find_element(By.ID, "input-password").send_keys(password)
    driver.find_element(By.XPATH, "//input[@value='Login']").click()

    result = None
    try:
        # Success case: My Account Dashboard visible
        dashboard_header = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'My Account')]"))
        )
        if dashboard_header.is_displayed():
            result = "PASS"
    except:
        # Failure case: Warning message visible
        try:
            warning = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'alert-danger')]"))
            )
            if warning.is_displayed():
                result = "FAIL"
        except:
            result = "UNKNOWN"

    print(f"Login attempt with {email}: {result}")
    driver.quit()

if __name__ == "__main__":
    for row in credentials:
        login_test(row["email"], row["password"])
