import pytest
from test.pages.pincode_page import PincodePage
import time
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
import allure

@pytest.mark.usefixtures("driver")
class TestPincodeFlow:

    @allure.step("Open pincode popup")
    def open_popup(self, pincode):
        pincode.open_pincode_popup()
        time.sleep(2)

    @allure.step("Enter pincode: {pincode_value}")
    def enter_and_save_pincode(self, pincode, pincode_value):
        pincode.tap_enter_pincode()
        pincode.enter_pincode(pincode_value)
        pincode.save_pincode()

    @allure.step("Get error message")
    def get_error(self, pincode):
        msg = pincode.get_error_message()
        allure.attach(msg, name="Error Message", attachment_type=allure.attachment_type.TEXT)
        return msg

    def test_open_pincode_popup(self, driver):
        pincode = PincodePage(driver)
        with allure.step("Opening pincode popup and verifying 'who' popup"):
            pincode.open_pincode_popup()
            if pincode.open_who_popup():
                pincode.close_drawer2()
                assert True
            else:
                pincode.close_drawer2()
                assert False

    def test_enter_valid_pincode(self, driver):
        pincode = PincodePage(driver)
        self.open_popup(pincode)
        self.enter_and_save_pincode(pincode, "560001")  # valid tier-1
        pincode.close_drawer()
        assert True

    @allure.title("Test invalid short pincode")
    def test_enter_invalid_short_pincode(self, driver):
        pincode = PincodePage(driver)
        self.open_popup(pincode)
        self.enter_and_save_pincode(pincode, "123")
        
        pincode_field = driver.find_element(AppiumBy.CLASS_NAME, "android.widget.EditText")
        pincode_field.clear()
        time.sleep(2)

        error_message = self.get_error(pincode)

        with allure.step("Validate error message for short pincode"):
            if "Please enter a valid pincode" in error_message:
                pincode.close_drawer()
                assert True
            else:
                pincode.close_drawer()
                assert False, f"Unexpected error message: {error_message}"

    @allure.title("Test invalid long pincode")
    def test_enter_invalid_long_pincode(self, driver):
        pincode = PincodePage(driver)
        self.open_popup(pincode)
        self.enter_and_save_pincode(pincode, "1234567")
        
        pincode_field = driver.find_element(AppiumBy.CLASS_NAME, "android.widget.EditText")
        pincode_field.clear()
        time.sleep(2)

        error_message = self.get_error(pincode)

        with allure.step("Validate error message for long pincode"):
            if "Please enter a valid pincode" in error_message:
                pincode.close_drawer()
                assert True
            else:
                pincode.close_drawer()
                assert False, f"Unexpected error message: {error_message}"

    @allure.title("Test pincode with special characters")
    def test_enter_special_char_pincode(self, driver):
        pincode = PincodePage(driver)
        self.open_popup(pincode)
        self.enter_and_save_pincode(pincode, "@#$$%%")

        pincode_field = driver.find_element(AppiumBy.CLASS_NAME, "android.widget.EditText")
        pincode_field.clear()
        time.sleep(2)

        error_message = self.get_error(pincode)

        with allure.step("Validate error message for special characters"):
            if "Please enter a valid pincode" in error_message:
                pincode.close_drawer()
                assert True
            else:
                pincode.close_drawer()
                assert False, f"Unexpected error message: {error_message}"

    @allure.title("Test empty pincode")
    def test_enter_empty_pincode(self, driver):
        pincode = PincodePage(driver)
        self.open_popup(pincode)
        self.enter_and_save_pincode(pincode, "")

        time.sleep(2)
        error_message = self.get_error(pincode)

        with allure.step("Validate error message for empty pincode"):
            if "Please enter a valid pincode" in error_message:
                pincode.close_drawer()
                assert True
            else:
                pincode.close_drawer()
                assert False, f"Unexpected error message: {error_message}"


    # def test_add_address(self, driver):
    #     pincode = PincodePage(driver)
    #     pincode.open_pincode_popup()
    #     pincode.tap_enter_pincode()
    #     pincode.enter_pincode("560002")
    #     pincode.save_pincode()
    #     assert pincode.is_address_present(), "Address should be saved"

    # def test_edit_address(self, driver):
    #     pincode = PincodePage(driver)
    #     pincode.edit_address()
    #     assert pincode.is_address_present(), "Edited address should still be present"

    # def test_delete_address(self, driver):
    #     pincode = PincodePage(driver)
    #     pincode.delete_address()
    #     assert not pincode.is_address_present(), "Address should be deleted"
