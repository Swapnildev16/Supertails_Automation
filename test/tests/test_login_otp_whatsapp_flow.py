import pytest
import time
from test.pages.login_page import LoginPage
from test.pages.otp_page import OTPPage
from test.resources.testdata import TestData

APP_PACKAGE = "com.coffye.dqiabm"

def test_login_whatsapp_flow(driver):
    # Reopen the app for WhatsApp login
    driver.activate_app(APP_PACKAGE)

    login = LoginPage(driver)
    otp_page = OTPPage(driver)

    # WhatsApp Login
    login.select_whatsapp_login()
    login.enter_phone_number(TestData.VALID_PHONE_WHATSAPP)
    login.tap_get_otp()

    print("Enter OTP received via WhatsApp manually on device (waiting 30s)...")
    time.sleep(30)  # Wait for manual OTP entry
