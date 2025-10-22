# core/driver_manager.py
from appium import webdriver
from appium.options.android import UiAutomator2Options

class DriverManager:
    def __init__(self):
        self.options = UiAutomator2Options()
        self.options.platform_name = "Android"
        self.options.platform_version = "15"  # match your device
        self.options.device_name = "ZA222QYF4F"
        self.options.automation_name = "UiAutomator2"
        self.options.app_package = "com.coffye.dqiabm"
        self.options.app_activity = "com.coffye.dqiabm.MainActivity"
        self.options.new_command_timeout = 3600
        self.options.connect_hardware_keyboard = True

        self.driver = None

    def start_driver(self):
        if not self.driver:
            # ✅ Remove /wd/hub
            self.driver = webdriver.Remote(
                "http://127.0.0.1:4723",
                options=self.options
            )
        return self.driver

    def stop_driver(self):
        if self.driver:
            self.driver.quit()
            self.driver = None
