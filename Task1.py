from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def test_login_dashboard():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://ecommerce-playground.lambdatest.io/index.php?route=account/login")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Step 1: Enter credentials
    wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys("abdul.proffv@gmail.com")
    driver.find_element(By.ID, "input-password").send_keys("Abdul@2016")

    # Step 2: Click Login button
    driver.find_element(By.XPATH, "//input[@value='Login']").click()

    # Step 3: Verify My Account Dashboard
    dashboard_header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'My Account')]"))
    )

    assert dashboard_header.is_displayed(), "❌ My Account Dashboard not displayed"
    print("✅ Test Passed: My Account Dashboard is displayed.")

    driver.quit()

if __name__ == "__main__":
    test_login_dashboard()
