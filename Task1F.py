import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def web_login(driver, wait, email, password):
    driver.get("https://ecommerce-playground.lambdatest.io/index.php?route=account/login")

    # Enter credentials
    wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys(email)
    driver.find_element(By.ID, "input-password").send_keys(password)
    driver.find_element(By.XPATH, "//input[@value='Login']").click()

    # Assertion: My Account Dashboard visible
    dashboard_header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'My Account')]"))
    )
    assert dashboard_header.is_displayed(), "❌ Login failed"
    print("✅ Login successful")

def test_wishlist_and_order_history():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    # Use reusable login module
    web_login(driver, wait, "abdul.proffv@gmail.com", os.getenv("ECOMMERCE_PASSWORD", "Abdul@2016"))

    # Step 1: Navigate to Wishlist
    driver.get("https://ecommerce-playground.lambdatest.io/index.php?route=account/wishlist")
    wishlist_header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h1[contains(text(),'Wish List')]"))
    )
    assert wishlist_header.is_displayed(), "❌ Wishlist page not visible"
    print("✅ Wishlist page reached")

    # Step 2: Navigate to Order History
    driver.get("https://ecommerce-playground.lambdatest.io/index.php?route=account/order")
    order_header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h1[contains(text(),'Order History')]"))
    )
    assert order_header.is_displayed(), "❌ Order History page not visible"
    print("✅ Order History page reached")

    driver.quit()

if __name__ == "__main__":
    test_wishlist_and_order_history()
