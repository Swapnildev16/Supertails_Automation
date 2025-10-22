# CommonFunctions.py
import time
from appium.webdriver.common.appiumby import AppiumBy

class CommonFunctions:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.timeout = timeout

    def find_element(self, locator):
        by, value = locator
        end_time = time.time() + self.timeout
        while time.time() < end_time:
            try:
                el = self.driver.find_element(by, value)
                if el.is_displayed():
                    return el
            except:
                pass
            time.sleep(0.5)
        raise Exception(f"Element {locator} not found after {self.timeout} seconds")

    def click_element(self, locator):
        el = self.find_element(locator)
        el.click()

    def send_keys(self, locator, text):
        el = self.find_element(locator)
        el.clear()
        el.send_keys(text)

    def get_elements(self, locator):
        by, value = locator
        return self.driver.find_elements(by, value)

    def is_element_present(self, locator):
        try:
            self.find_element(locator)
            return True
        except:
            return False
    def get_text(self, locator):
   
        el = self.find_element(locator)
        return el.text.strip() if el and el.text else ""