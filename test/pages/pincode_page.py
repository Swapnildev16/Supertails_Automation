from test.resources.locators import PincodeLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions

class PincodePage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_pincode_popup(self):
        self.click_element(PincodeLocators.PINCODE_HEADER)

    def open_who_popup(self):
        return self.is_element_present(PincodeLocators.WHO_POPUP)

    def tap_enter_pincode(self):
        self.click_element(PincodeLocators.ENTER_PINCODE_BTN)

    def enter_pincode(self, code):
        self.send_keys(PincodeLocators.PINCODE_INPUT, code)

    def save_pincode(self):
        self.click_element(PincodeLocators.SAVE_BTN)

    def close_drawer(self):
        self.click_element(PincodeLocators.Close1)
    def close_drawer2(self):
        self.click_element(PincodeLocators.Close2)

    def get_error_message(self):
        return self.get_text(PincodeLocators.ERROR_MESSAGE)

    # def is_address_present(self):
    #     return self.is_element_present(PincodeLocators.ADDRESS_LIST)

    # def edit_address(self):
    #     self.click(PincodeLocators.EDIT_BTN)

    # def delete_address(self):
    #     self.click(PincodeLocators.DELETE_BTN)
