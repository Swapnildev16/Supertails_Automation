from test.resources.locators import PharmacyLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions

class PharmacyPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_pharmacy_section(self):
        self.click(PharmacyLocators.PHARMACY_TAB)

    def select_medicine_category(self):
        self.click(PharmacyLocators.MEDICINE_CATEGORY)

    def get_page_header(self):
        return self.get_text(PharmacyLocators.PAGE_HEADER)
