import pytest
import time
from test.pages.login_page import LoginPage
from test.pages.otp_page import OTPPage
from test.resources.testdata import TestData

APP_PACKAGE = "com.coffye.dqiabm"

def test_login_sms_flow(driver):
    login = LoginPage(driver)
    otp_page = OTPPage(driver)

    # SMS Login
    login.select_sms_login()
    login.enter_phone_number(TestData.VALID_PHONE_SMS)
    login.tap_get_otp()

    print("Enter OTP received via SMS manually on device (waiting 30s)...")
    time.sleep(30)  # Wait for manual OTP entry

    # Close app after SMS login
    driver.terminate_app(APP_PACKAGE)
