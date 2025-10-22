# login_page.py
from core.utilitiesApp.CommonFunctions import CommonFunctions
from test.resources.locators import LoginLocators

class LoginPage:
    def __init__(self, driver):
        self.common = CommonFunctions(driver)

    def select_sms_login(self):
        self.common.click(LoginLocators.SMS_LOGIN_TAB)

    def select_whatsapp_login(self):
        self.common.click(LoginLocators.WHATSAPP_LOGIN_TAB)

    def enter_phone_number(self, phone):
        self.common.send_keys(LoginLocators.PHONE_FIELD, phone)

    def tap_get_otp(self):
        self.common.click(LoginLocators.GET_OTP_BUTTON)
