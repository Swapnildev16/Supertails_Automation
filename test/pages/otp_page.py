# otp_page.py
from core.utilitiesApp.CommonFunctions import CommonFunctions
from test.resources.locators import OTPLocators

class OTPPage:
    def __init__(self, driver):
        self.common = CommonFunctions(driver)

    def enter_otp(self, otp):
        self.common.send_keys(OTPLocators.OTP_FIELDS, otp)

    def tap_verify(self):
        self.common.click(OTPLocators.VERIFY_BUTTON)

    def tap_resend_otp(self):
        self.common.click(OTPLocators.RESEND_OTP)

    def use_fallback_whatsapp(self):
        self.common.click(OTPLocators.FALLBACK_WHATSAPP)

    def use_fallback_sms(self):
        self.common.click(OTPLocators.FALLBACK_SMS)
