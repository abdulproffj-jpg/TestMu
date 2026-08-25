from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def test_search_and_add_to_cart():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://ecommerce-playground.lambdatest.io/")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Step 1: Search for iPhone
    search_box = wait.until(EC.presence_of_element_located((By.NAME, "search")))
    search_box.send_keys("iPhone")
    driver.find_element(By.XPATH, "//button[@class='type-text']").click()

    # Step 2: Store the first search result name
    first_result = wait.until(
        EC.presence_of_element_located((By.XPATH, "(//div[@class='caption']//a)[1]"))
    )
    product_name = first_result.text.strip()
    print(f"First search result: {product_name}")

    # Step 3: Add that product to the cart (scroll + JS click)
    add_to_cart_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "(//div[@class='product-thumb']//button[@title='Add to Cart'])[1]"))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", add_to_cart_button)
    driver.execute_script("arguments[0].click();", add_to_cart_button)

    # Step 4: Navigate directly to Shopping Cart page
    driver.get("https://ecommerce-playground.lambdatest.io/index.php?route=checkout/cart")

    # Step 5: Assertion - cart summary contains the product name
    cart_summary = wait.until(
        EC.presence_of_element_located((By.XPATH, "//table[@class='table table-bordered']//td[@class='text-left']/a"))
    )
    cart_item_name = cart_summary.text.strip()

    assert product_name in cart_item_name, f"❌ Cart does not contain {product_name}, found {cart_item_name}"
    print(f"✅ Test Passed: Cart contains {product_name}")

    driver.quit()

if __name__ == "__main__":
    test_search_and_add_to_cart()