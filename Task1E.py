import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def test_api_and_ui_homepage():
    # Step 1: API GET request
    response = requests.get("https://ecommerce-playground.lambdatest.io/")
    assert response.status_code == 200, f"❌ API call failed, status {response.status_code}"
    print("✅ API response status is 200")

    # Step 2: UI step - load homepage
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://ecommerce-playground.lambdatest.io/")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Step 3: Assertion - homepage element visible (search box)
    search_box = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//input[@name='search']"))
    )
    assert search_box.is_displayed(), "❌ Homepage search box not visible"
    print("✅ Homepage search box is visible")

    driver.quit()

if __name__ == "__main__":
    test_api_and_ui_homepage()
