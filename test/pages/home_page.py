# home_page.py
from core.utilitiesApp.CommonFunctions import CommonFunctions
from test.resources.locators import HomeLocators

class HomePage:
    def __init__(self, driver):
        self.common = CommonFunctions(driver)

    def is_home_displayed(self):
        return self.common.is_element_present(HomeLocators.DASHBOARD)
