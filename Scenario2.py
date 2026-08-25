from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_proverbial_app():
    caps = {
        "platformName": "Android",
        "deviceName": "R5CY127CAJF",   # your adb device ID
        "automationName": "UiAutomator2",
        "appPackage": "com.lambdatest.proverbial",
        "appActivity": "com.lambdatest.proverbial.MainActivity",
    }

    options = UiAutomator2Options().load_capabilities(caps)
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    wait = WebDriverWait(driver, 15)

    # Wait for the color button and click it
    color_btn = wait.until(
        EC.element_to_be_clickable((AppiumBy.ID, "com.lambdatest.proverbial:id/color"))
    )
    color_btn.click()
    print("✅ Color button clicked")

    # Optional: check if a success message or color change occurs
    try:
        success_msg = wait.until(
            EC.presence_of_element_located((AppiumBy.ID, "com.lambdatest.proverbial:id/success"))
        )
        assert success_msg.is_displayed(), "❌ Success message not visible"
        print("✅ Success message displayed")
    except Exception:
        print("ℹ️ No success message found after color click")

    time.sleep(2)
    driver.quit()

if __name__ == "__main__":
    test_proverbial_app()
